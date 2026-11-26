#!/usr/bin/env python3
"""Distance-only baseline: indicator kriging from wells + P-field simulation.

The benchmark every geology-aware model must beat (spec section 9). It uses only the
conditioning wells, never the seismic, so its uncertainty is a function of distance alone.

1. Reservoir indicator logs from the wells, inside the evaluation window.
2. Ordinary indicator kriging, layer by layer (each time sample kriged laterally from the wells'
   values at that sample) with an exponential covariance. The weights depend only on well
   positions, so one solve serves every depth. The practical range is chosen by leave-one-well-
   out cross-validation (Brier score on the held-out well's voxel indicators).
3. P-field simulation (Srivastava 1992): a spatially correlated uniform field U, thresholded
   against the kriged probability P (reservoir where U < P). Realizations honour the wells
   exactly (P is 0 or 1 there) and carry lateral correlation, so the scoring harness can apply
   the full success rule, connectivity included.

Outputs (window-only, shape il x xl x (z1 - z0)):
  prob.npy (float16)   real_000.npy ... (uint8)   meta.json (range, cross-validation table)
Score with scoring.py ... --window-only --realizations OUT_DIR (or --prob OUT_DIR/prob.npy).

Usage:
  python baseline_ik.py --labels L --config C --split S --fold 0 --wells W.npz --n-real 16 --out runs/ik_f0
"""
from __future__ import annotations

import argparse
import json
import time
import tomllib
from pathlib import Path

import numpy as np
from scipy import ndimage
from scipy.special import ndtr

from parihaka_audit import load_array, to_il_xl_z
from scoring import reservoir_lut
from wells import block_id_map


def cov(h, a, nugget):
    return (1 - nugget) * np.exp(-3.0 * h / a) + nugget * (h == 0)


def ok_weights(xy_wells, xy_targets, a, nugget, chunk=None):
    """Ordinary-kriging weights (n_targets x n_wells) with an exponential covariance."""
    n = len(xy_wells)
    D = np.sqrt(((xy_wells[:, None, :] - xy_wells[None, :, :]) ** 2).sum(-1))
    K = np.ones((n + 1, n + 1)); K[:n, :n] = cov(D, a, nugget); K[n, n] = 0.0
    Kinv = np.linalg.inv(K)
    chunk = chunk or max(2000, int(4e7 // max(n * xy_wells.shape[1], 1)))   # bounds memory; values do not depend on it
    out = np.empty((len(xy_targets), n), np.float32)
    for s in range(0, len(xy_targets), chunk):
        t = xy_targets[s:s + chunk]
        d = np.sqrt(((t[:, None, :] - xy_wells[None, :, :]) ** 2).sum(-1))
        k = np.concatenate([cov(d, a, 0.0), np.ones((len(t), 1))], axis=1)  # no nugget off-data
        out[s:s + chunk] = (k @ Kinv.T)[:, :n]
    return out


def ok_variance(xy_wells, xy_targets, a, nugget, sill, chunk=None):
    """Ordinary-kriging variance at the targets (same exponential covariance, scaled by `sill`)."""
    n = len(xy_wells)
    D = np.sqrt(((xy_wells[:, None, :] - xy_wells[None, :, :]) ** 2).sum(-1))
    K = np.ones((n + 1, n + 1)); K[:n, :n] = cov(D, a, nugget); K[n, n] = 0.0
    Kinv = np.linalg.inv(K)
    chunk = chunk or max(2000, int(4e7 // max(n * xy_wells.shape[1], 1)))
    out = np.empty(len(xy_targets), np.float32)
    for s in range(0, len(xy_targets), chunk):
        t = xy_targets[s:s + chunk]
        d = np.sqrt(((t[:, None, :] - xy_wells[None, :, :]) ** 2).sum(-1))
        k = np.concatenate([cov(d, a, 0.0), np.ones((len(t), 1))], axis=1)
        out[s:s + chunk] = sill * np.clip(1.0 - np.einsum("ij,jk,ik->i", k, Kinv, k), 0, None)
    return out


def loo_sq_err(xy, v, a, nugget):
    """Leave-one-well-out squared error of an ordinarily kriged scalar (thickness or depth)."""
    e = []
    for j in range(len(xy)):
        m = np.arange(len(xy)) != j
        e.append((ok_weights(xy[m], xy[j:j + 1], a, nugget)[0] @ v[m] - v[j]) ** 2)
    return float(np.mean(e))


def correlated_gaussian(rng, shape2d, sigma_lat):
    f = max(1, int(sigma_lat // 3))
    small = tuple(max(2, -(-s // f)) for s in shape2d)
    g = ndimage.gaussian_filter(rng.standard_normal(small).astype(np.float32), sigma_lat / f)
    if f > 1:
        g = ndimage.zoom(g, (shape2d[0] / small[0], shape2d[1] / small[1]), order=1)[:shape2d[0], :shape2d[1]]
    return (g - g.mean()) / (g.std() + 1e-9)


def load_attributes(adir, names):
    """Attribute maps, NaNs filled from the nearest valid trace, standardized over the map."""
    out = {}
    for n in names:
        m = np.load(Path(adir) / f"{n}.npy").astype(np.float64)
        bad = ~np.isfinite(m)
        if bad.any():
            _, (ii, xx) = ndimage.distance_transform_edt(bad, return_indices=True)
            m = m[ii, xx]
        out[n] = (m - m.mean()) / (m.std() + 1e-12)
    return out


def drift_fit(X, v):
    """Least squares with intercept; returns coefficients (intercept first)."""
    A = np.column_stack([np.ones(len(v)), X]) if X.size else np.ones((len(v), 1))
    return np.linalg.lstsq(A, v, rcond=None)[0]


def drift_eval(beta, X):
    return beta[0] + (X @ beta[1:] if X.size else 0.0)


def loo_rk(xy, v, X, a, nugget, folds=None):
    """Cross-validated squared error of regression kriging (drift refitted without the held-out wells).
    folds=None: leave one well out. Otherwise a list of (held_out, train) index arrays, e.g. from
    block_folds(): whole blocks held out, as in the blind-block test."""
    if folds is None:
        folds = [(np.array([j]), np.flatnonzero(np.arange(len(xy)) != j)) for j in range(len(xy))]
    e = []
    for ho, m in folds:
        if len(m) < X.shape[1] + 2:
            continue
        beta = drift_fit(X[m], v[m]); res = v[m] - drift_eval(beta, X[m])
        pred = drift_eval(beta, X[ho]) + ok_weights(xy[m], xy[ho], a, nugget) @ res
        e.extend(((np.ravel(pred) - v[ho]) ** 2).tolist())
    return float(np.mean(e))


def block_folds(xy, split, shape_il_xl):
    """Leave-one-block-out folds on the split's lateral blocks: each block's wells are predicted from the
    wells outside that block and its buffer, so the CV distances match the blind-block test."""
    ids = block_id_map(split, shape_il_xl)
    buf = int(split["buffer_traces"])
    il, xl = xy[:, 0].astype(int), xy[:, 1].astype(int)
    folds = []
    for k, b in enumerate(split["blocks"]):
        ho = np.flatnonzero(ids[il, xl] == k)
        if ho.size == 0:
            continue
        near = (il >= b["il0"] - buf) & (il < b["il1"] + buf) & (xl >= b["xl0"] - buf) & (xl < b["xl1"] + buf)
        folds.append((ho, np.flatnonzero(~near)))
    return folds


def select_rk(xy, v, maps, candidates, ranges, nugget, max_terms, folds_fn=None):
    """Pick (attribute subset, range) by cross-validation (leave-one-well-out, or the folds that
    folds_fn(xy) returns); the empty subset is plain kriging."""
    folds = folds_fn(xy) if folds_fn else None
    il, xl = xy[:, 0].astype(int), xy[:, 1].astype(int)
    subsets = [()] + [(c,) for c in candidates]
    if max_terms >= 2:
        subsets += [(c1, c2) for i, c1 in enumerate(candidates) for c2 in candidates[i + 1:]]
    table = {}
    for sub in subsets:
        if len(v) < len(sub) + 3:  # too few wells to fit this drift and still krige
            continue
        X = np.column_stack([maps[c][il, xl] for c in sub]) if sub else np.empty((len(v), 0))
        for r in ranges:
            table[(sub, r)] = loo_rk(xy, v, X, r, nugget, folds)
    best = min(table, key=table.get)
    return best, {f"{'+'.join(k[0]) or 'none'}@{k[1]:g}": round(e, 3) for k, e in table.items()}


def run_map_mode(a, xy, ind, shape, out, rng):
    """2.5D mapping, what a geoscientist does with wells only: krige net reservoir thickness and the
    depth (time) of the reservoir interval, simulate thickness as kriged mean + kriging std x a
    correlated Gaussian field (exact at wells), and place each column's reservoir as one contiguous
    interval centred on the kriged depth."""
    n_il, n_xl, nz = shape
    t_w = ind.sum(1).astype(float)
    has = t_w > 0
    zc_w = np.array([np.nonzero(r)[0].mean() if r.any() else np.nan for r in ind])
    ii, xx = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij")
    tg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float)
    maps = load_attributes(a.attributes, sorted(set(a.thickness_attrs + a.depth_attrs))) if a.attributes else {}
    # coordinates per path-cost weight beta (REGISTRY #11); beta 0 = straight-line distance (the benchmark)
    coords = {0.0: (xy, tg)}
    geo_info = {}
    if getattr(a, "geo_lineament", None):
        assert not maps, "geology-path distance is a wells-only variant (no attribute drift)"
        from geo_distance import embed
        lin = np.load(a.geo_lineament)
        for b in a.geo_betas:
            if b > 0:
                E, geo_info[str(b)] = embed(lin, b)
                coords[float(b)] = (E[xy[:, 0].astype(int), xy[:, 1].astype(int)], E.reshape(-1, E.shape[-1]))
    def pick(xy_sub, v, attrs):
        """(beta, (subset, range), cv table) with the smallest CV error; folds always from the real positions."""
        folds = a.folds_fn(xy_sub) if a.folds_fn else None
        ff = (lambda q, f=folds: f) if folds is not None else None
        best = None
        for b, (cxy, _) in coords.items():
            cxy_sub = cxy if xy_sub is xy else cxy[has]
            key, table = select_rk(cxy_sub, v, maps, attrs, a.ranges, a.nugget, a.max_terms, ff)
            err = min(table.values())
            if best is None or err < best[0] - 1e-12:
                best = (err, b, key, {f"beta{b:g}:{k}": e for k, e in table.items()})
        return best[1:]
    # REGISTRY #13: analog-trained ML drift (dense labels outside the test fold); the wells' residuals are kriged
    D_ml, ml_info = None, None
    if getattr(a, "ml_attributes", None):
        import ml_drift
        assert not maps and len(coords) == 1, "ML drift replaces the attribute drift and the path distance"
        D_ml, ml_info = ml_drift.train(a.ml_attributes, a.t_true, a.split, a.fold, seed=a.seed,
                                       ranges=a.ranges if getattr(a, "ml_variogram", False) else None, nugget=a.nugget)
        t_fit = t_w - D_ml[xy[:, 0].astype(int), xy[:, 1].astype(int)]
    else:
        t_fit = t_w
    # thickness: regression kriging on the chosen attributes (none = ordinary kriging)
    beta_t_geo, (sub_t, a_t), cv_t = pick(xy, t_fit, a.thickness_attrs if maps else [])
    if ml_info and "range_residual_oob" in ml_info:   # REGISTRY #16: range from the dense out-of-block residuals
        ml_info["range_cv_wells"] = a_t; a_t = ml_info["range_residual_oob"]
    xy_t, tg_t = coords[beta_t_geo]
    Xw = np.column_stack([maps[c][xy[:, 0].astype(int), xy[:, 1].astype(int)] for c in sub_t]) if sub_t else np.empty((len(t_w), 0))
    beta_t = drift_fit(Xw, t_fit); res_t = t_fit - drift_eval(beta_t, Xw)
    Xg = np.column_stack([maps[c].ravel() for c in sub_t]) if sub_t else np.empty((tg.shape[0], 0))
    t_mean = (drift_eval(beta_t, Xg) + ok_weights(xy_t, tg_t, a_t, a.nugget) @ res_t).reshape(n_il, n_xl)
    sill_t = ml_info["sill_residual_train"] if ml_info else (float(res_t.var()) or 1.0)
    t_sd = np.sqrt(ok_variance(xy_t, tg_t, a_t, a.nugget, sill_t)).reshape(n_il, n_xl)
    if D_ml is not None:
        t_mean = t_mean + D_ml
    recal = None
    if getattr(a, "recal_attributes", None):   # REGISTRY #12: learned sd multiplier, fitted on the training folds only
        import kriging_recal as kr
        assert not maps and beta_t_geo == 0.0, "recalibration is defined on the plain block-CV map"
        recal, hi, fmaps = kr.train(xy, t_w, a.t_true, a.split, a.fold, None, a.nugget, a_t, np.load(a.recal_lineament),
                                    a.recal_attributes, seed=a.seed)
        Xg_r = kr.features(tg[:, 0].astype(int), tg[:, 1].astype(int), xy[:, 0].astype(int), xy[:, 1].astype(int), hi, fmaps)
        mult = kr.multiplier(recal, Xg_r).reshape(n_il, n_xl)
        recal["test_multiplier_quantiles"] = [float(q) for q in np.quantile(mult, [0.1, 0.5, 0.9])]
        t_sd = t_sd * mult
    # depth of the reservoir interval, from wells that have reservoir
    if has.sum() >= 3:
        beta_z_geo, (sub_z, a_z), cv_z = pick(xy[has], zc_w[has], a.depth_attrs if maps else [])
        xy_z, tg_z = coords[beta_z_geo][0][has], coords[beta_z_geo][1]
        Xwz = np.column_stack([maps[c][xy[has, 0].astype(int), xy[has, 1].astype(int)] for c in sub_z]) if sub_z else np.empty((int(has.sum()), 0))
        beta_z = drift_fit(Xwz, zc_w[has]); res_z = zc_w[has] - drift_eval(beta_z, Xwz)
        Xgz = np.column_stack([maps[c].ravel() for c in sub_z]) if sub_z else np.empty((tg.shape[0], 0))
        zc = (drift_eval(beta_z, Xgz) + ok_weights(xy_z, tg_z, a_z, a.nugget) @ res_z).reshape(n_il, n_xl)
    else:
        sub_z, a_z, cv_z, beta_z_geo = (), max(a.ranges), {}, 0.0
        zc = np.full((n_il, n_xl), np.nanmean(zc_w) if has.any() else nz / 2.0)
    z = np.arange(nz, dtype=np.float32)[None, None, :]
    mean_res = np.zeros(shape, np.float32)
    for r in range(a.n_real):
        t = np.clip(t_mean + t_sd * correlated_gaussian(rng, (n_il, n_xl), a_t / 4.0), 0, nz)
        real = (z >= (zc - t / 2)[..., None]) & (z < (zc + t / 2)[..., None])
        np.save(out / f"real_{r:03d}.npy", real.astype(np.uint8)); mean_res += real
    np.save(out / "prob.npy", (mean_res / a.n_real).astype(np.float16))
    uses = bool(sub_t or sub_z)
    return {"method": ("2.5D mapping with seismic attributes as external drift (regression kriging)" if maps else
                       "2.5D mapping: kriged net-reservoir thickness (mean + kriging std x correlated Gaussian field) "
                       "and kriged reservoir depth; one contiguous interval per column"),
            "uses_seismic": uses, "thickness_drift": list(sub_t), "depth_drift": list(sub_z),
            "thickness_drift_coef": [float(b) for b in beta_t],
            "range_thickness": a_t, "range_depth": a_z,
            "sd_recalibration": recal, "ml_drift": ml_info,
            "path_cost_beta_thickness": beta_t_geo, "path_cost_beta_depth": beta_z_geo, "path_embedding": geo_info, "loo_thickness_sq_err": cv_t, "loo_depth_sq_err": cv_z,
            "range_at_grid_edge": a_t in (min(a.ranges), max(a.ranges))}


def loo_brier(xy, ind, a, nugget):
    """Leave-one-well-out Brier score on the voxel indicators (standard for choosing an indicator
    variogram range). Scoring each held-out well's *success* instead is a poor criterion: with
    voxels treated as independent, P(count >= H) is nearly 0 or 1 whatever the range."""
    err = []
    for j in range(len(xy)):
        m = np.arange(len(xy)) != j
        w = ok_weights(xy[m], xy[j:j + 1], a, nugget)
        err.append(((np.clip(w @ ind[m], 0, 1)[0] - ind[j]) ** 2).mean())
    return float(np.mean(err))


def correlated_uniform(rng, shape, sigma_lat, sigma_z):
    """Uniform(0,1) field with Gaussian-shaped lateral correlation; built coarse, then upsampled."""
    f = max(1, int(sigma_lat // 3))
    small = tuple(max(2, -(-s // f)) for s in shape[:2]) + (shape[2],)
    g = ndimage.gaussian_filter(rng.standard_normal(small).astype(np.float32), (sigma_lat / f, sigma_lat / f, sigma_z))
    if f > 1:
        g = ndimage.zoom(g, (shape[0] / small[0], shape[1] / small[1], 1), order=1)[:shape[0], :shape[1]]
    g = (g - g.mean()) / (g.std() + 1e-9)
    return ndtr(g).astype(np.float32)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--labels", required=True, help="truth volume (only used for its shape and label coding)")
    ap.add_argument("--config", required=True); ap.add_argument("--split", required=True)
    ap.add_argument("--fold", type=int, default=0); ap.add_argument("--wells", required=True)
    ap.add_argument("--n-real", type=int, default=16)
    ap.add_argument("--ranges", type=float, nargs="+", default=[25, 50, 100, 200, 400, 800, 1600, 3200, 6400])
    ap.add_argument("--nugget", type=float, default=0.05)
    ap.add_argument("--sigma-z", type=float, default=2.0, help="vertical correlation of the P-field (samples)")
    ap.add_argument("--mode", choices=["voxel", "map"], default="voxel",
                    help="voxel: layer-wise indicator kriging + P-field; map: 2.5D thickness/depth mapping")
    ap.add_argument("--attributes", help="folder of attribute maps (seismic_attributes.py); map mode only")
    ap.add_argument("--thickness-attrs", nargs="+", default=["bright_samples", "rms"])
    ap.add_argument("--depth-attrs", nargs="+", default=["bright_center_t", "envelope_peak_t"])
    ap.add_argument("--max-terms", type=int, default=2, help="most attributes in one drift")
    ap.add_argument("--cv", choices=["loo", "blocks"], default="loo",
                    help="map mode: choose ranges/drifts by leave-one-well-out (default, the frozen benchmark) or by "
                         "leave-one-block-out on the split's blocks (better for many wells: matches blind-block distances)")
    ap.add_argument("--geo-lineament", help="lineament_map.npy: measure distance along the cheapest path on a cost map "
                    "1 + beta x (lineament > 90th pct), beta chosen by CV from --geo-betas (map mode, REGISTRY #11)")
    ap.add_argument("--geo-betas", type=float, nargs="+", default=[0, 1, 2, 5])
    ap.add_argument("--recal-attributes", help="attribute folder: learn a thickness-sd multiplier from geology features on the "
                    "training folds (blind re-kriging vs dense labels; REGISTRY #12). Needs --recal-lineament")
    ap.add_argument("--recal-lineament", help="lineament_map.npy for --recal-attributes")
    ap.add_argument("--ml-variogram", action="store_true", help="with --ml-attributes: residual range from the out-of-block "
                    "residual semivariogram of the training folds (REGISTRY #16), not from the wells' CV")
    ap.add_argument("--ml-attributes", help="attribute folder: thickness drift learned by gradient boosting on the dense labels "
                    "outside the test fold, wells' residuals kriged (REGISTRY #13)")
    ap.add_argument("--seed", type=int, default=0); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    t0 = time.time()
    cfg = tomllib.loads(Path(a.config).read_text()); dec = cfg["decision"]
    labels = to_il_xl_z(load_array(a.labels), cfg["parihaka"]["axis_order"], [])
    n_il, n_xl, n_z = labels.shape
    z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z)
    H = dec["net_thickness_samples"]
    lut = reservoir_lut(cfg, labels)
    W = np.load(a.wells)
    xy = np.column_stack([W["il"], W["xl"]]).astype(float)
    ind = lut[W["facies"][:, z0:z1].astype(np.int64)].astype(np.float32)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    split = json.loads(Path(a.split).read_text())
    a.folds_fn = (lambda q: block_folds(q, split, (n_il, n_xl))) if a.cv == "blocks" else None
    if a.recal_attributes or a.ml_attributes:   # dense truth thickness, used only on the training folds' blocks (kriging_recal.train)
        a.t_true = lut[np.asarray(labels[:, :, z0:z1]).astype(np.int64)].sum(-1).astype(float)
        a.split = split

    if a.mode == "map":
        info = run_map_mode(a, xy, ind, (n_il, n_xl, z1 - z0), out, np.random.default_rng([a.seed, a.fold]))
        meta = info | {"n_wells": int(len(xy)), "n_real": a.n_real, "window": [z0, z1], "cv": a.cv,
                       "fold": a.fold, "seed": a.seed, "runtime_s": round(time.time() - t0, 1)}
        (out / "meta.json").write_text(json.dumps(meta, indent=2))
        print(f"[ik-map] fold {a.fold}: thickness drift {info['thickness_drift'] or 'none'} range {info['range_thickness']}, "
              f"depth drift {info['depth_drift'] or 'none'} range {info['range_depth']}, "
              f"{a.n_real} realizations in {meta['runtime_s']} s -> {out}")
        return
    cv = {r: loo_brier(xy, ind, r, a.nugget) for r in a.ranges}
    best = min(cv, key=cv.get)
    at_edge = best in (min(a.ranges), max(a.ranges))
    print(f"[ik] {len(xy)} wells, LOO Brier by range {cv} -> range {best}" + ("  (AT GRID EDGE)" if at_edge else ""))

    ii, xx = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij")
    w = ok_weights(xy, np.column_stack([ii.ravel(), xx.ravel()]).astype(float), best, a.nugget)
    P = np.clip(w @ ind, 0, 1).reshape(n_il, n_xl, z1 - z0).astype(np.float32)
    del w
    np.save(out / "prob.npy", P.astype(np.float16))

    rng = np.random.default_rng([a.seed, a.fold])
    sigma_lat = best / 4.0
    for r in range(a.n_real):
        U = correlated_uniform(rng, P.shape, sigma_lat, a.sigma_z)
        np.save(out / f"real_{r:03d}.npy", (U < P).astype(np.uint8))
    meta = {"method": "ordinary indicator kriging (layer-wise, exponential covariance) + P-field simulation",
            "uses_seismic": False, "n_wells": int(len(xy)), "range_traces": best, "nugget": a.nugget,
            "loo_voxel_brier_by_range": cv, "range_at_grid_edge": at_edge, "pfield_sigma_lateral": sigma_lat, "pfield_sigma_z": a.sigma_z,
            "n_real": a.n_real, "window": [z0, z1], "fold": a.fold, "seed": a.seed,
            "runtime_s": round(time.time() - t0, 1)}
    (out / "meta.json").write_text(json.dumps(meta, indent=2))
    print(f"[ik] fold {a.fold}: range {best}, {a.n_real} realizations in {meta['runtime_s']} s -> {out}")


if __name__ == "__main__":
    main()
