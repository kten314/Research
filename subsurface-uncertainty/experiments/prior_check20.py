#!/usr/bin/env python3
"""REGISTRY #20 prior predictive check: do real surveys' well outcomes look typical under prior v4?
Real: the benchmark's 300-well sets (one per fold; test blocks excluded by construction), outcomes from the facies
columns. Prior: N maps, 300 random wells in a rectangle with the survey's aspect ratio. Statistics: success rate,
fraction of wells with zero net, median net/H among non-zero wells, success-indicator semivariogram at lags
0.02, 0.05, 0.1, 0.2, 0.4 of the survey's longer side. Pass: every real statistic within the prior's 2.5-97.5%.
Usage: python experiments/prior_check20.py [N_PRIOR]
"""
import json, sys, tomllib
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
import prior4  # noqa: E402
from parihaka_audit import load_array, to_il_xl_z  # noqa: E402
from scoring import reservoir_lut  # noqa: E402

LAGS = [0.02, 0.05, 0.1, 0.2, 0.4]
DS = {"parihaka": ("/mnt/user-data/uploads/phase1/data/parihaka_full/parihaka_labels_train.npz", ROOT / "phase1.toml", "/tmp/ikpar_map"),
      "f3": ("/tmp/f3/f3_labels.npy", "/tmp/f3/f3.toml", "/tmp/f3/bench")}


def stats(xy, net):
    ind = (net >= 1).astype(float); nz = net[net > 0]
    d = np.sqrt(((xy[:, None] - xy[None]) ** 2).sum(-1)); dd = (ind[:, None] - ind[None]) ** 2
    out = {"success_rate": ind.mean(), "zero_frac": (net == 0).mean(), "median_net_nonzero": float(np.median(nz)) if nz.size else 0.0}
    for h in LAGS:
        m = (d > 0.75 * h) & (d < 1.25 * h)
        out[f"gamma_{h}"] = 0.5 * dd[m].mean() if m.any() else np.nan
    return out


def real_wells(name):
    lab_p, cfg_p, bench = DS[name]; cfg = tomllib.loads(Path(cfg_p).read_text()); dec = cfg["decision"]
    lab = to_il_xl_z(load_array(lab_p), cfg["parihaka"]["axis_order"], []); n_il, n_xl, n_z = lab.shape; lut = reservoir_lut(cfg, lab); del lab
    z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z); H = dec["net_thickness_samples"]; M = max(n_il, n_xl)
    sets = []
    for f in range(4):
        W = np.load(f"{bench}/wells_n300_f{f}.npz")
        net = lut[W["facies"][:, z0:z1].astype(np.int64)].sum(1) / H
        sets.append((np.column_stack([W["il"] / M, W["xl"] / M]), net))
    return sets, (n_il / M, n_xl / M)


def prior_stats(n, aspect, seed):
    rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        T, _ = prior4.sample_map(rng)
        xy = np.column_stack([rng.uniform(0, aspect[0], 300), rng.uniform(0, aspect[1], 300)])
        ij = np.minimum((xy * prior4.G).astype(int), prior4.G - 1)
        out.append(stats(xy, T[ij[:, 0], ij[:, 1]]))
    return out


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000; report = {}; ok_all = True
    for name in DS:
        sets, aspect = real_wells(name); P = prior_stats(N, aspect, seed=20)
        keys = list(P[0]); report[name] = {}
        for k in keys:
            pv = np.array([p[k] for p in P], float); pv = pv[np.isfinite(pv)]
            lo, hi = np.percentile(pv, [2.5, 97.5])
            for fi, (xy, net) in enumerate(sets):
                r = stats(xy, net)[k]; pct = float((pv < r).mean() * 100); inside = bool(lo <= r <= hi); ok_all &= inside
                report[name].setdefault(k, []).append({"fold": fi, "real": round(float(r), 4), "prior_pct": round(pct, 1), "inside": inside})
            vals = report[name][k]
            print(f"{name:9s} {k:20s} prior 2.5-97.5%: [{lo:.3f}, {hi:.3f}]   real by fold: " +
                  "  ".join(f"{v['real']:.3f} ({v['prior_pct']:.0f}%){'' if v['inside'] else ' OUT'}" for v in vals), flush=True)
    print("PASS" if ok_all else "FAIL"); json.dump(report, open("/tmp/prior_check20.json", "w"), indent=1)
