#!/usr/bin/env python3
"""Scoring harness: grades any model's prediction for one fold against truth, per the decision spec.

A model hands in ONE of
  --realizations  R x (il, xl, z) array (.npy) or a folder of .npy volumes: equiprobable
                  reservoir realizations (bool/0-1, or facies labels if --realizations-are-labels)
  --prob          (il, xl, z) per-voxel reservoir probability
From realizations, P(success) per candidate is the fraction of realizations in which the success
rule holds (>= H reservoir samples in connected bodies with footprint >= A). This is the honest
route. From a probability cube alone, P(count >= H) is computed assuming independent voxels and
ignoring connectivity; the report labels it as such.

Every report also scores three references on the same candidates:
  prior     constant P = success rate of the conditioning wells
  nearest   distance-only: P decays from the nearest well's outcome to the prior (e-folding L)
  oracle    the truth itself (sanity: Brier 0)

Metrics (candidates in the fold's test blocks, spec section 8):
  Brier, log loss, ECE + reliability table, AUC, top-k hit rate (k = 20% of candidates),
  realized payoff and regret at C/V from the config, voxel Brier/ECE.
Thesis test: squared error per candidate regressed on standardized log-distance to the nearest
well, a fault-between indicator (different fault compartment from the nearest well; needs
--fault-block), and imaging damage (1 - quality; needs --quality). 95% CIs from a bootstrap
over test blocks.

Usage:
  python scoring.py --labels L.npy --config audit.toml --split split.json --fold 0 \
      --wells wells.npz (--realizations R.npy | --prob P.npy) [--fault-block FB.npy] \
      [--quality Q.npy] --name my_model --out scores/my_model_f0
"""
from __future__ import annotations

import argparse
import csv
import json
import tomllib
from pathlib import Path

import numpy as np
from scipy import ndimage

from parihaka_audit import connected_success, detect_label_base, load_array, to_il_xl_z
from wells import block_id_map, column_compartment, fold_masks


# ----------------------------------------------------------------------------- truth & rule
def reservoir_lut(cfg, labels):
    names = cfg["parihaka"]["class_names"]
    base, _ = detect_label_base(labels, len(names))
    lut = np.zeros(len(names) + base, bool)
    for nm in cfg["parihaka"]["sand_prone"]:
        lut[names.index(nm) + base] = True
    return lut


def success_counts(res_window: np.ndarray, H: int, A: int) -> np.ndarray:
    """Per-trace count of reservoir samples in connected bodies with footprint >= A."""
    cc, _ = connected_success(res_window, [H], [A], 1)
    return cc[A]


def p_count_at_least(p: np.ndarray, H: int) -> np.ndarray:
    """P(sum of independent Bernoulli(p_k) >= H) along the last axis (Poisson-binomial DP)."""
    shp = p.shape[:-1]
    dist = np.zeros(shp + (H + 1,)); dist[..., 0] = 1.0
    for k in range(p.shape[-1]):
        pk = p[..., k]
        new = dist * (1 - pk[..., None])
        new[..., 1:] += dist[..., :-1] * pk[..., None]
        new[..., H] += dist[..., H] * pk  # state H absorbs: ">= H" stays ">= H" either way
        dist = new
    return dist[..., H]


# ----------------------------------------------------------------------------------- metrics
def ece_table(p, y, bins=10):
    edges = np.linspace(0, 1, bins + 1)
    idx = np.clip(np.digitize(p, edges) - 1, 0, bins - 1)
    rows, ece = [], 0.0
    for b in range(bins):
        m = idx == b
        if m.any():
            rows.append({"bin": f"{edges[b]:.1f}-{edges[b+1]:.1f}", "n": int(m.sum()),
                         "mean_p": float(p[m].mean()), "observed": float(y[m].mean())})
            ece += m.mean() * abs(p[m].mean() - y[m].mean())
    return float(ece), rows


def auc(p, y):
    pos, neg = p[y == 1], p[y == 0]
    if pos.size == 0 or neg.size == 0:
        return float("nan")
    r = np.argsort(np.argsort(np.concatenate([pos, neg]))) + 1
    # average ranks for ties
    allv = np.concatenate([pos, neg]); order = np.argsort(allv); ranks = np.empty_like(r, float)
    sv = allv[order]; i = 0
    while i < sv.size:
        j = i
        while j + 1 < sv.size and sv[j + 1] == sv[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2 + 1; i = j + 1
    return float((ranks[:pos.size].sum() - pos.size * (pos.size + 1) / 2) / (pos.size * neg.size))


def score(p, y, C, V):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    ece, rel = ece_table(p, y)
    k = max(1, int(round(0.2 * p.size)))
    top = np.argsort(-p, kind="stable")[:k]
    drill = p > C / V
    payoff = float((V * y[drill] - C).sum())
    oracle = float(((V - C) * y).sum())
    return {"n": int(p.size), "base_rate": float(y.mean()), "brier": float(((p - y) ** 2).mean()),
            "log_loss": float(-(y * np.log(p) + (1 - y) * np.log(1 - p)).mean()), "ece": ece, "auc": auc(p, y),
            "top20pct_hit_rate": float(y[top].mean()), "n_drilled": int(drill.sum()), "payoff": payoff,
            "oracle_payoff": oracle, "regret": oracle - payoff,
            "regret_per_candidate": (oracle - payoff) / p.size, "reliability": rel}


def thesis_regression(err, covars: dict, groups, n_boot=500, seed=0):
    names = list(covars)
    X = np.column_stack([np.ones_like(err)] + [(covars[n] - covars[n].mean()) / (covars[n].std() + 1e-12) for n in names])
    beta = np.linalg.lstsq(X, err, rcond=None)[0]
    rng = np.random.default_rng(seed)
    ug = np.unique(groups); boots = []
    for _ in range(n_boot):
        pick = rng.choice(ug, size=ug.size, replace=True)
        rows = np.concatenate([np.nonzero(groups == g)[0] for g in pick])
        boots.append(np.linalg.lstsq(X[rows], err[rows], rcond=None)[0])
    boots = np.array(boots)
    lo, hi = np.percentile(boots, [2.5, 97.5], axis=0)
    return {n: {"coef": float(beta[i + 1]), "ci95": [float(lo[i + 1]), float(hi[i + 1])],
                "excludes_zero": bool(lo[i + 1] > 0 or hi[i + 1] < 0)} for i, n in enumerate(names)} | \
           {"intercept": float(beta[0]), "n_candidates": int(err.size), "n_groups": int(ug.size),
            "note": "coefficients on standardized covariates; units = change in squared error per 1 SD"}


# --------------------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--labels", required=True); ap.add_argument("--config", required=True)
    ap.add_argument("--split", required=True); ap.add_argument("--fold", type=int, default=0)
    ap.add_argument("--wells", required=True)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--realizations"); g.add_argument("--prob")
    ap.add_argument("--realizations-are-labels", action="store_true",
                    help="realizations hold facies codes; map them with the config's reservoir classes")
    ap.add_argument("--window-only", action="store_true",
                    help="--prob / --realizations arrays are already cropped to the evaluation window, in (il, xl, z) order")
    ap.add_argument("--fault-block"); ap.add_argument("--quality")
    ap.add_argument("--lineament", help="lineament_map.npy from the audit: adds a 'lineament between candidate and "
                                         "nearest well' covariate (for volumes without fault truth, e.g. Parihaka)")
    ap.add_argument("--lineament-crossings", type=int, default=3,
                    help="high-lineament traces (> 90th percentile) a path must cross to count")
    ap.add_argument("--nearest-length", type=float, default=30.0, help="traces, e-folding of the 'nearest' reference")
    ap.add_argument("--model-cache", help="npz: reuse the model's P(success) and mean reservoir cube from an earlier "
                    "scoring of the same model and fold (written if missing). Lets one model be scored against "
                    "several well sets without re-reading its realizations")
    ap.add_argument("--name", default="model"); ap.add_argument("--out", required=True)
    a = ap.parse_args()

    cfg = tomllib.loads(Path(a.config).read_text()); dec = cfg["decision"]
    order = cfg["parihaka"]["axis_order"]
    labels = to_il_xl_z(load_array(a.labels), order, [])
    n_il, n_xl, n_z = labels.shape
    z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z)
    H, A = dec["net_thickness_samples"], dec["min_footprint_traces"]
    C, V = dec["well_cost"], dec["success_value"]
    split = json.loads(Path(a.split).read_text())
    test, _ = fold_masks(split, a.fold, (n_il, n_xl))
    lut = reservoir_lut(cfg, labels)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)

    # candidates: the audit's lattice, inside this fold's test blocks
    sp = dec["candidate_spacing_traces"]
    lattice = np.zeros((n_il, n_xl), bool); lattice[sp // 2::sp, sp // 2::sp] = True
    ci, cx = np.nonzero(lattice & test)
    if ci.size == 0:
        raise SystemExit("No candidates in this fold's test blocks")
    res = lut[np.asarray(labels[:, :, z0:z1]).astype(np.int64)]
    sc_true = success_counts(res, H, A)
    y = (sc_true[ci, cx] >= H).astype(float)
    # joint metric: connected reservoir volume (samples in bodies with footprint >= A) per test block
    blocks_test = [b for b in split["blocks"] if b["fold"] == a.fold]
    def block_volumes(sc):
        return np.array([sc[b["il0"]:b["il1"], b["xl0"]:b["xl1"]].mean() for b in blocks_test])  # per trace
    vol_true = block_volumes(sc_true)
    vol_real = None

    # model P(success)
    method = None
    p_model = None
    cache = Path(a.model_cache) if a.model_cache else None
    if cache is not None and cache.exists():
        Z = np.load(cache)
        assert np.array_equal(Z["ci"], ci) and np.array_equal(Z["cx"], cx), "model cache is for other candidates"
        p_model, mean_res, method = Z["p_model"], Z["mean_res"].astype(np.float32), str(Z["method"])
        vol_real = Z["vol_real"] if "vol_real" in Z.files else None
    elif a.realizations:
        rp = Path(a.realizations)
        files = sorted(f for f in rp.glob("*.npy") if f.name != "prob.npy") if rp.is_dir() else None
        vols = [np.load(f, mmap_mode="r") for f in files] if files is not None else list(np.load(rp, mmap_mode="r"))
        hits = np.zeros(ci.size); vol_real = []
        mean_res = np.zeros((n_il, n_xl, z1 - z0), np.float32)
        for v in vols:
            v = np.asarray(v) if a.window_only else to_il_xl_z(np.asarray(v), order, [])[:, :, z0:z1]
            r = lut[v.astype(np.int64)] if a.realizations_are_labels else v > 0.5
            sc = success_counts(r, H, A)
            hits += sc[ci, cx] >= H
            vol_real.append(block_volumes(sc))
            mean_res += r
        vol_real = np.array(vol_real)
        p_model = hits / len(vols); mean_res /= len(vols)
        method = f"realizations (n={len(vols)}), full success rule incl. connectivity"
    elif a.prob:
        pc = load_array(a.prob)
        mean_res = np.asarray(pc if a.window_only else to_il_xl_z(pc, order, [])[:, :, z0:z1], np.float32)
        p_model = p_count_at_least(mean_res[ci, cx].astype(np.float64), H)
        method = "probability cube: P(count >= H) assuming independent voxels, connectivity ignored"
    if cache is not None and not cache.exists() and p_model is not None:
        cache.parent.mkdir(parents=True, exist_ok=True)
        extra = {"vol_real": vol_real} if vol_real is not None else {}
        np.savez(cache, ci=ci, cx=cx, p_model=p_model, mean_res=mean_res.astype(np.float16), method=method, **extra)

    # references from the wells
    W = np.load(a.wells)
    wi, wx = W["il"], W["xl"]
    w_res = lut[W["facies"][:, z0:z1].astype(np.int64)]
    w_success = (w_res.sum(1) >= H).astype(float)
    prior = float(w_success.mean()) if w_success.size else 0.5
    d2 = (ci[:, None] - wi[None, :]) ** 2 + (cx[:, None] - wx[None, :]) ** 2
    nn = d2.argmin(1); dist = np.sqrt(d2[np.arange(ci.size), nn])
    w8 = np.exp(-dist / a.nearest_length)
    refs = {"prior": np.full(ci.size, prior),
            "nearest": w8 * w_success[nn] + (1 - w8) * prior,
            "oracle": y.copy()}

    results = {}
    if p_model is not None:
        results[a.name] = score(p_model, y, C, V) | {"method": method}
    for k, v in refs.items():
        results[k] = score(v, y, C, V) | {"method": {"prior": "constant = well success rate",
                                                      "nearest": f"distance-only decay, L = {a.nearest_length} traces",
                                                      "oracle": "truth"}[k]}

    # voxel metrics (test columns, window)
    if p_model is not None:
        tm = test[..., None] & np.ones((1, 1, z1 - z0), bool)
        pv, yv = mean_res[tm].astype(np.float64), res[tm].astype(float)
        e, _ = ece_table(np.clip(pv, 0, 1), yv)
        results[a.name]["voxel"] = {"brier": float(((pv - yv) ** 2).mean()), "ece": e, "reservoir_fraction": float(yv.mean())}

    # thesis test
    covars = {"log_distance_to_nearest_well": np.log1p(dist)}
    if a.fault_block:
        fb = to_il_xl_z(load_array(a.fault_block), order, [])
        c_cand = column_compartment(fb, ci, cx, z0, z1)
        c_well = W["compartment"] if "compartment" in W.files else column_compartment(fb, wi, wx, z0, z1)
        covars["fault_between_candidate_and_nearest_well"] = (c_cand != c_well[nn]).astype(float)
    if a.quality:
        q = np.load(a.quality)
        covars["imaging_damage"] = 1 - q[ci, cx]
    if a.lineament:
        lin = np.load(a.lineament); hi = lin > np.percentile(lin, 90)
        n_cross = np.empty(ci.size)
        for n in range(ci.size):
            i1, x1, i2, x2 = ci[n], cx[n], wi[nn[n]], wx[nn[n]]
            L = int(np.ceil(max(abs(i2 - i1), abs(x2 - x1)))) + 1
            t = np.linspace(0, 1, L)
            n_cross[n] = hi[np.rint(i1 + t * (i2 - i1)).astype(int), np.rint(x1 + t * (x2 - x1)).astype(int)].sum()
        covars["lineament_between_candidate_and_nearest_well"] = (n_cross >= a.lineament_crossings).astype(float)
    groups = block_id_map(split, (n_il, n_xl))[ci, cx]
    thesis = {}
    for k in ([a.name] if p_model is not None else []) + ["nearest"]:
        pk = p_model if k == a.name else refs[k]
        thesis[k] = thesis_regression((pk - y) ** 2, covars, groups)
    if p_model is not None:
        # Relative test: where does the model beat the distance-only reference most? Location effects
        # that change every model's error (local base rate, confounding with faults) cancel out.
        thesis[f"{a.name} minus nearest"] = thesis_regression((p_model - y) ** 2 - (refs["nearest"] - y) ** 2, covars, groups)

    with open(out / "candidates.csv", "w", newline="") as f:
        w = csv.writer(f)
        cols = ["il", "xl", "truth", "block"] + list(covars) + ([a.name] if p_model is not None else []) + list(refs)
        w.writerow(cols)
        for n in range(ci.size):
            w.writerow([ci[n], cx[n], int(y[n]), groups[n]] + [round(float(covars[c][n]), 4) for c in covars] +
                       ([round(float(p_model[n]), 4)] if p_model is not None else []) + [round(float(refs[r][n]), 4) for r in refs])
    if vol_real is not None:
        # CRPS of each block's connected reservoir volume (energy form), and whether truth falls in the 10-90% range
        X = vol_real
        crps = np.abs(X - vol_true).mean(0) - 0.5 * np.abs(X[:, None, :] - X[None, :, :]).mean((0, 1))
        lo, hi = np.percentile(X, 10, axis=0), np.percentile(X, 90, axis=0)
        results[a.name]["joint"] = {
            "what": "connected reservoir samples per trace (bodies with footprint >= A) in each test block",
            "blocks": [b["block"] for b in blocks_test], "truth": vol_true.round(3).tolist(),
            "mean": X.mean(0).round(3).tolist(), "p10": lo.round(3).tolist(), "p90": hi.round(3).tolist(),
            "crps": crps.round(4).tolist(), "mean_crps": float(crps.mean()),
            "coverage_80": float(((vol_true >= lo) & (vol_true <= hi)).mean())}
    summary = {"fold": a.fold, "H": H, "A": A, "C": C, "V": V, "window": [z0, z1], "n_wells": int(wi.size),
               "well_mode": str(W["mode"]) if "mode" in W.files else "", "results": results, "thesis_test": thesis}
    (out / "scores.json").write_text(json.dumps(summary, indent=2))
    write_report(out, summary)
    print(f"[score] fold {a.fold}: {ci.size} candidates, base rate {y.mean():.2f} -> {out}/report.md")


def write_report(out: Path, s: dict):
    L = [f"# Scores, fold {s['fold']}\n",
         f"Success rule: ≥ {s['H']} reservoir samples in bodies with footprint ≥ {s['A']} traces, window {s['window']}. "
         f"Drill if P > C/V = {s['C'] / s['V']:.2f}. Conditioning wells: {s['n_wells']} ({s['well_mode']}).\n",
         "| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |",
         "|---|---|---|---|---|---|---|---|---|"]
    for k, r in s["results"].items():
        L.append(f"| {k} | {r['brier']:.3f} | {r['log_loss']:.3f} | {r['ece']:.3f} | {r['auc']:.3f} | "
                 f"{r['top20pct_hit_rate']:.2f} | {r['n_drilled']}/{r['n']} | {r['regret']:.1f} | {r['method']} |")
    base = next(iter(s["results"].values()))
    L.append(f"\nCandidates {base['n']}, base rate {base['base_rate']:.2f}, oracle payoff {base['oracle_payoff']:.1f}.\n")
    for k, r in s["results"].items():
        if "voxel" in r:
            L.append(f"Voxel level ({k}): Brier {r['voxel']['brier']:.4f}, ECE {r['voxel']['ece']:.4f}, "
                     f"reservoir fraction {r['voxel']['reservoir_fraction']:.3f}.\n")
            L.append(f"Reliability ({k}):\n\n| bin | n | mean P | observed |\n|---|---|---|---|")
            L += [f"| {b['bin']} | {b['n']} | {b['mean_p']:.2f} | {b['observed']:.2f} |" for b in r["reliability"]]
            L.append("")
    L.append("## Thesis test\nSquared error per candidate regressed on standardized covariates; 95% CI from a bootstrap "
             "over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the "
             "distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* "
             "coefficient on the fault and imaging terms there (the model gains most where geology, not distance, "
             "matters). Absolute rows are confounded: covariates also track the local success rate.\n")
    for k, t in s["thesis_test"].items():
        L.append(f"**{k}** ({t['n_candidates']} candidates, {t['n_groups']} blocks):\n")
        L += [f"- {c}: {v['coef']:+.4f} [{v['ci95'][0]:+.4f}, {v['ci95'][1]:+.4f}]{' *' if v['excludes_zero'] else ''}"
              for c, v in t.items() if isinstance(v, dict)]
        L.append("")
    L.append("`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.\n")
    (out / "report.md").write_text("\n".join(L))


if __name__ == "__main__":
    main()
