#!/usr/bin/env python3
"""REGISTRY #22: on the #21 synthetic-check tasks, indicator kriging vs regression kriging with the features vs an oracle linear fit."""
import json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
import pfn20, pfn21  # noqa: E402


def rk_predict(w, ind, wf, q, qf, lam=1.0):
    X = np.column_stack([np.ones(len(w)), wf]); R = lam * np.eye(X.shape[1]); R[0, 0] = 0
    beta = np.linalg.solve(X.T @ X + R, X.T @ ind)
    res = ind - X @ beta
    trend_q = np.column_stack([np.ones(len(q)), qf]) @ beta
    if len(w) >= 3 and np.ptp(res) > 1e-9:
        rq = _ok(w, res, q)
    else:
        rq = np.zeros(len(q))
    return np.clip(trend_q + rq, 0, 1)


def _ok(w, v, q, ranges=(0.01, 0.03, 0.1, 0.3, 1.0), nugget=0.05):
    """ordinary kriging of a continuous variable, exponential covariance, LOO range (as pfn20.ik_predict, no clipping)."""
    def cov(d, r): return (1 - nugget) * np.exp(-d / r) + nugget * (d == 0)
    n = len(w); dww = np.sqrt(((w[:, None] - w[None]) ** 2).sum(-1)); best, br = 1e18, ranges[0]
    for r in ranges:
        A = np.block([[cov(dww, r), np.ones((n, 1))], [np.ones((1, n)), np.zeros((1, 1))]]); Ai = np.linalg.pinv(A)
        e = float(((Ai[:n, :n] @ v / np.diag(Ai)[:n]) ** 2).mean())
        if e < best: best, br = e, r
    A = np.block([[cov(dww, br), np.ones((n, 1))], [np.ones((1, n)), np.zeros((1, 1))]])
    dqw = np.sqrt(((q[:, None] - w[None]) ** 2).sum(-1)); b = np.column_stack([cov(dqw, br), np.ones(len(q))])
    lam = np.linalg.solve(A + 1e-9 * np.eye(n + 1), b.T).T
    return lam[:, :n] @ v


if __name__ == "__main__":
    rng = np.random.default_rng([pfn21.SEED, 999]); out = {}
    for n in [5, 15, 40, 300]:
        rows = []
        for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 100):
            w, net, wf, q, qf, y, rho = pfn21.sample_task(rng, n)
            w, wf, q, qf = (x.astype(float) for x in (w, wf, q, qf)); ind = (net >= 1).astype(float)
            pk = pfn20.ik_predict(w, ind, q); pr = rk_predict(w, ind, wf, q, qf)
            Xq = np.column_stack([np.ones(len(q)), qf]); po = np.clip(Xq @ np.linalg.lstsq(Xq, y, rcond=None)[0], 0, 1)
            rows.append((float(rho), ((pk - y) ** 2).mean(), ((pr - y) ** 2).mean(), ((po - y) ** 2).mean(), ((y.mean() - y) ** 2).mean()))
        r = np.array(rows); res = {}
        for lab, sel in [("all", r[:, 0] >= 0), ("rho=0", r[:, 0] == 0), ("0<rho<0.3", (r[:, 0] > 0) & (r[:, 0] < 0.3)), ("rho>=0.3", r[:, 0] >= 0.3)]:
            res[lab] = {"n": int(sel.sum()), "ik": float(r[sel, 1].mean()), "rk": float(r[sel, 2].mean()), "oracle_linear": float(r[sel, 3].mean()), "constant": float(r[sel, 4].mean())}
        out[n] = res
        print(f"{n:3d} wells: " + "  ".join(f"{k} (n={v['n']}): ik {v['ik']:.4f} rk {v['rk']:.4f} oracle-lin {v['oracle_linear']:.4f} const {v['constant']:.4f}" for k, v in res.items()), flush=True)
    json.dump(out, open("/tmp/diag22.json", "w"), indent=1)
