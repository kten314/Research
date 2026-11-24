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


def cov(h, a, nugget):
    return (1 - nugget) * np.exp(-3.0 * h / a) + nugget * (h == 0)


def ok_weights(xy_wells, xy_targets, a, nugget, chunk=200_000):
    """Ordinary-kriging weights (n_targets x n_wells) with an exponential covariance."""
    n = len(xy_wells)
    D = np.sqrt(((xy_wells[:, None, :] - xy_wells[None, :, :]) ** 2).sum(-1))
    K = np.ones((n + 1, n + 1)); K[:n, :n] = cov(D, a, nugget); K[n, n] = 0.0
    Kinv = np.linalg.inv(K)
    out = np.empty((len(xy_targets), n), np.float32)
    for s in range(0, len(xy_targets), chunk):
        t = xy_targets[s:s + chunk]
        d = np.sqrt(((t[:, None, :] - xy_wells[None, :, :]) ** 2).sum(-1))
        k = np.concatenate([cov(d, a, 0.0), np.ones((len(t), 1))], axis=1)  # no nugget off-data
        out[s:s + chunk] = (k @ Kinv.T)[:, :n]
    return out


def ok_variance(xy_wells, xy_targets, a, nugget, sill, chunk=200_000):
    """Ordinary-kriging variance at the targets (same exponential covariance, scaled by `sill`)."""
    n = len(xy_wells)
    D = np.sqrt(((xy_wells[:, None, :] - xy_wells[None, :, :]) ** 2).sum(-1))
    K = np.ones((n + 1, n + 1)); K[:n, :n] = cov(D, a, nugget); K[n, n] = 0.0
    Kinv = np.linalg.inv(K)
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


def run_map_mode(a, xy, ind, shape, out, rng):
    """2.5D mapping, what a geoscientist does with wells only: krige net reservoir thickness and the
    depth (time) of the reservoir interval, simulate thickness as kriged mean + kriging std x a
    correlated Gaussian field (exact at wells), and place each column's reservoir as one contiguous
    interval centred on the kriged depth."""
    n_il, n_xl, nz = shape
    t_w = ind.sum(1).astype(float)
    has = t_w > 0
    zc_w = np.array([np.nonzero(r)[0].mean() if r.any() else np.nan for r in ind])
    cv_t = {r: loo_sq_err(xy, t_w, r, a.nugget) for r in a.ranges}
    a_t = min(cv_t, key=cv_t.get)
    if has.sum() >= 3:
        cv_z = {r: loo_sq_err(xy[has], zc_w[has], r, a.nugget) for r in a.ranges}
        a_z = min(cv_z, key=cv_z.get)
    else:
        cv_z, a_z = {}, max(a.ranges)
    ii, xx = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij")
    tg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float)
    t_mean = (ok_weights(xy, tg, a_t, a.nugget) @ t_w).reshape(n_il, n_xl)
    t_sd = np.sqrt(ok_variance(xy, tg, a_t, a.nugget, float(t_w.var()) or 1.0)).reshape(n_il, n_xl)
    zc = ((ok_weights(xy[has], tg, a_z, a.nugget) @ zc_w[has]).reshape(n_il, n_xl) if has.sum() >= 1
          else np.full((n_il, n_xl), nz / 2.0))
    z = np.arange(nz, dtype=np.float32)[None, None, :]
    mean_res = np.zeros(shape, np.float32)
    for r in range(a.n_real):
        t = np.clip(t_mean + t_sd * correlated_gaussian(rng, (n_il, n_xl), a_t / 4.0), 0, nz)
        real = (z >= (zc - t / 2)[..., None]) & (z < (zc + t / 2)[..., None])
        np.save(out / f"real_{r:03d}.npy", real.astype(np.uint8)); mean_res += real
    np.save(out / "prob.npy", (mean_res / a.n_real).astype(np.float16))
    return {"method": "2.5D mapping: kriged net-reservoir thickness (mean + kriging std x correlated Gaussian field) "
                      "and kriged reservoir depth; one contiguous interval per column",
            "range_thickness": a_t, "range_depth": a_z, "loo_thickness_sq_err": cv_t, "loo_depth_sq_err": cv_z,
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

    if a.mode == "map":
        info = run_map_mode(a, xy, ind, (n_il, n_xl, z1 - z0), out, np.random.default_rng([a.seed, a.fold]))
        meta = info | {"uses_seismic": False, "n_wells": int(len(xy)), "n_real": a.n_real, "window": [z0, z1],
                       "fold": a.fold, "seed": a.seed, "runtime_s": round(time.time() - t0, 1)}
        (out / "meta.json").write_text(json.dumps(meta, indent=2))
        print(f"[ik-map] fold {a.fold}: thickness range {info['range_thickness']}, depth range {info['range_depth']}, "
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
