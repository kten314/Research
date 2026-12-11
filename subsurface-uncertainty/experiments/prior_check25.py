#!/usr/bin/env python3
"""REGISTRY #25 prior predictive check for prior v6: #20 statistics + n1 (thin-success share) + n2 (neighbour agreement)."""
import json, sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "experiments"))
import prior4, prior6  # noqa: E402
prior6.install()
import prior_check20 as pc  # noqa: E402


def new_stats(xy, net):
    s = net >= 1; out = {"n1_thin_share": float((net[s] < 1.5).mean()) if s.sum() >= 5 else np.nan}
    _, idx = cKDTree(xy).query(xy, 5); a = s[idx[:, 1:]].all(1)
    out["n2_P_S_given_4S"] = float(s[a].mean()) if a.sum() >= 5 else np.nan
    return out


def all_stats(xy, net):
    d = pc.stats(xy, net); d.update(new_stats(xy, net)); return d


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000; ok = True; rep = {}
    for name in ("parihaka", "f3"):
        sets, aspect = pc.real_wells(name)
        rng = np.random.default_rng(25); P = []
        for _ in range(N):
            T, _ = prior4.sample_map(rng); xy = np.column_stack([rng.uniform(0, aspect[0], 300), rng.uniform(0, aspect[1], 300)])
            ij = np.minimum((xy * prior4.G).astype(int), prior4.G - 1); P.append(all_stats(xy, T[ij[:, 0], ij[:, 1]]))
        rep[name] = {}
        for k in P[0]:
            pv = np.array([p[k] for p in P], float); pv = pv[np.isfinite(pv)]; lo, hi = np.percentile(pv, [2.5, 97.5]); c10, c90 = np.percentile(pv, [10, 90])
            vals = []
            for xy, net in sets:
                r = all_stats(xy, net)[k]; inside = bool(lo <= r <= hi) if np.isfinite(r) else True
                central = bool(c10 <= r <= c90) if (k == "n1_thin_share" and name == "parihaka") else True
                ok &= inside and central; vals.append((r, float((pv < r).mean() * 100), inside, central))
            rep[name][k] = vals
            print(f"{name:9s} {k:18s} prior 2.5-97.5 [{lo:.3f},{hi:.3f}] 10-90 [{c10:.3f},{c90:.3f}]  real: " +
                  "  ".join(f"{v[0]:.3f}({v[1]:.0f}%){'' if v[2] else ' OUT'}{'' if v[3] else ' TAIL'}" for v in vals), flush=True)
    print("PASS" if ok else "FAIL"); json.dump(rep, open("/tmp/prior_check25.json", "w"), indent=1, default=float)
