#!/usr/bin/env python3
"""REGISTRY #21 prior predictive check: do real (label-free feature, well outcome) pairs look typical under prior v5?
Real: the #18 maps ssl_pc1..8 (z-scored per survey) at the benchmark's 300-well sets (test blocks excluded), net/H
from the wells. Prior: N maps of prior v5, 300 random wells in a rectangle with the survey's aspect.
Statistics: s1 max_j |Spearman(f_j, net)|; s2 adjusted R^2 of OLS net ~ features; s3/s4 median over channels of the
feature semivariogram at lags 0.02 / 0.1. Pass: every real statistic within the prior's 2.5-97.5%.
Usage: python experiments/prior_check21.py [N_PRIOR]
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
import prior4, prior5  # noqa: E402

FEATS = {"parihaka": "/tmp/apf_h20/attributes_ssl", "f3": "/tmp/f3/attributes_ssl"}
LAGS = (0.02, 0.1)


def stats(xy, net, f):
    s1 = max(abs(spearmanr(f[:, j], net).correlation) if np.ptp(net) > 0 else 0.0 for j in range(f.shape[1]))
    X = np.column_stack([np.ones(len(net)), f]); beta, *_ = np.linalg.lstsq(X, net, rcond=None)
    r2 = 1 - ((net - X @ beta) ** 2).sum() / max(((net - net.mean()) ** 2).sum(), 1e-12); n, k = f.shape
    out = {"s1_max_abs_spearman": float(s1), "s2_adj_r2": float(1 - (1 - r2) * (n - 1) / (n - k - 1))}
    d = np.sqrt(((xy[:, None] - xy[None]) ** 2).sum(-1))
    for name, h in zip(("s3_gamma_0.02", "s4_gamma_0.1"), LAGS):
        m = (d > 0.75 * h) & (d < 1.25 * h)
        out[name] = float(np.median([0.5 * ((f[:, j][:, None] - f[:, j][None]) ** 2)[m].mean() for j in range(f.shape[1])])) if m.any() else np.nan
    return out


def real_sets(name):
    e = json.load(open(f"/tmp/pfn20/eval20_{name}.json")); M, H = e["M"], e["H"]
    maps = np.stack([np.load(f"{FEATS[name]}/ssl_pc{k + 1}.npy") for k in range(prior5.K)])
    maps = (maps - maps.mean((1, 2), keepdims=True)) / maps.std((1, 2), keepdims=True)
    sets = []
    for f in range(4):
        w = e["wells"][f"n300_f{f}"]; il, xl = np.array(w["il"]), np.array(w["xl"])
        sets.append((np.column_stack([il, xl]) / M, np.array(w["cnt"]) / H, maps[:, il, xl].T))
    return sets, (maps.shape[1] / M, maps.shape[2] / M)


def prior_stats(n, aspect, seed):
    rng = np.random.default_rng(seed); out = []; G = prior4.G
    for _ in range(n):
        T, _ = prior4.sample_map(rng); F, _ = prior5.sample_features(rng, T, aspect)
        xy = np.column_stack([rng.uniform(0, aspect[0], 300), rng.uniform(0, aspect[1], 300)])
        ij = np.minimum((xy * G).astype(int), G - 1)
        out.append(stats(xy, T[ij[:, 0], ij[:, 1]], F[:, ij[:, 0], ij[:, 1]].T))
    return out


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000; report = {}; ok_all = True
    for name in FEATS:
        sets, aspect = real_sets(name); P = prior_stats(N, aspect, seed=21); report[name] = {}
        for k in P[0]:
            pv = np.array([p[k] for p in P], float); pv = pv[np.isfinite(pv)]; lo, hi = np.percentile(pv, [2.5, 97.5])
            for fi, (xy, net, f) in enumerate(sets):
                r = stats(xy, net, f)[k]; pct = float((pv < r).mean() * 100); inside = bool(lo <= r <= hi); ok_all &= inside
                report[name].setdefault(k, []).append({"fold": fi, "real": round(r, 4), "prior_pct": round(pct, 1), "inside": inside})
            v = report[name][k]
            print(f"{name:9s} {k:20s} prior 2.5-97.5%: [{lo:.3f}, {hi:.3f}]   real by fold: " +
                  "  ".join(f"{x['real']:.3f} ({x['prior_pct']:.0f}%){'' if x['inside'] else ' OUT'}" for x in v), flush=True)
    print("PASS" if ok_all else "FAIL"); json.dump(report, open("/tmp/prior_check21.json", "w"), indent=1)
