#!/usr/bin/env python3
"""REGISTRY #24 D2 (where B2' loses to kriging on Parihaka) and D3 (feature informativeness at the 300-well sets)."""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd

LAT = 20


def d2(bench="/tmp/ikpar_map"):
    out = {}
    for n in (40, 300):
        frames = []
        for f in range(4):
            a = pd.read_csv(f"{bench}/scores/pfn23_n{n}_f{f}/candidates.csv"); b = pd.read_csv(f"{bench}/scores/mapblk_n{n}_f{f}/candidates.csv")
            m = a.merge(b[["il", "xl", "ik_mapblk"]], on=["il", "xl"]); m["fold"] = f
            look = {(r.il, r.xl): r.truth for r in m.itertuples()}
            m["edge"] = [any(look.get((i + di, x + dx), t) != t for di, dx in ((LAT, 0), (-LAT, 0), (0, LAT), (0, -LAT)))
                         for i, x, t in zip(m.il, m.xl, m.truth)]
            frames.append(m)
        m = pd.concat(frames); m["excess"] = (m.pfn23 - m.truth) ** 2 - (m.ik_mapblk - m.truth) ** 2
        m["dist_tercile"] = pd.qcut(m.log_distance_to_nearest_well, 3, labels=["near", "mid", "far"])
        res = {}
        for scope, sel in (("all folds", m.fold >= 0), ("fold 3", m.fold == 3)):
            s = m[sel]; tot = s.excess.sum(); r = {"n": int(len(s)), "total_excess": round(float(tot), 3), "mean_excess": round(float(s.excess.mean()), 4)}
            for fac in ("dist_tercile", "lineament_between_candidate_and_nearest_well", "edge", "truth"):
                g = s.groupby(fac, observed=True).agg(n=("excess", "size"), ex=("excess", "sum"))
                r[fac] = {str(k): {"share_of_candidates": round(v.n / len(s), 3), "excess": round(float(v.ex), 3),
                                   "share_of_excess": round(float(v.ex / tot), 3) if tot > 0 else None} for k, v in g.iterrows()}
            clear = [f"{fac}={k}" for fac in ("dist_tercile", "lineament_between_candidate_and_nearest_well", "edge", "truth")
                     for k, v in r[fac].items() if tot > 0 and v["share_of_excess"] is not None and v["share_of_excess"] >= 2 / 3 and v["share_of_candidates"] <= 1 / 3]
            r["clear_pattern"] = clear; res[scope] = r
        out[n] = res
    return out


def d3():
    FE = {"parihaka": ("/tmp/apf_h20/attributes_ssl", "/tmp/apf_h20/attributes"), "f3": ("/tmp/f3/attributes_ssl", "/tmp/f3/attributes")}
    HAND = ["bright_samples", "rms", "bright_center_t", "envelope_peak_t"]; rng = np.random.default_rng(24); out = {}

    def cv_r2(X, y, k=5, lam=1.0):
        idx = rng.permutation(len(y)); folds = np.array_split(idx, k); pred = np.zeros_like(y)
        for te in folds:
            tr = np.setdiff1d(idx, te); mu, sd = X[tr].mean(0), X[tr].std(0) + 1e-9; Xt = (X[tr] - mu) / sd
            A = np.column_stack([np.ones(len(tr)), Xt]); R = lam * np.eye(A.shape[1]); R[0, 0] = 0
            beta = np.linalg.solve(A.T @ A + R, A.T @ y[tr]); pred[te] = np.column_stack([np.ones(len(te)), (X[te] - mu) / sd]) @ beta
        return float(1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum())

    for ds, (ssl, hand) in FE.items():
        e = json.load(open(f"/tmp/pfn20/eval20_{ds}.json")); H = e["H"]
        L = np.stack([np.load(f"{ssl}/ssl_pc{k + 1}.npy") for k in range(8)]); Hm = np.stack([np.load(f"{hand}/{a}.npy") for a in HAND])
        rows = []
        for f in range(4):
            w = e["wells"][f"n300_f{f}"]; il, xl = np.array(w["il"]), np.array(w["xl"]); y = np.array(w["cnt"], float) / H
            XL, XH = L[:, il, xl].T, Hm[:, il, xl].T; XH = np.where(np.isnan(XH), np.nanmean(XH, 0), XH)  # NaN traces (no bright event) -> column mean
            rows.append({"learned": cv_r2(XL, y), "hand": cv_r2(XH, y), "both": cv_r2(np.hstack([XL, XH]), y)})
        out[ds] = {k: [round(r[k], 3) for r in rows] + [round(float(np.mean([r[k] for r in rows])), 3)] for k in ("learned", "hand", "both")}
    return out


if __name__ == "__main__":
    r = {"D2": d2(), "D3": d3()}; json.dump(r, open("/tmp/diag24/d2d3.json", "w"), indent=1); print(json.dumps(r, indent=1))
