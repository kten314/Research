"""Combine two models' P(success) by logistic stacking, fitted leave-one-fold-out.

For test fold f the weights are fitted on the other folds' candidates (each of which is itself an
out-of-sample prediction for its own fold), so fold f's truth is never used to make fold f's prediction.

    python stack_models.py --a-runs scores/unet_n300_f* --a-model unet \
        --b-runs scores/mapblk_n300_f* --b-model ik_mapblk --name stack --out scores_stack/n300
Writes one score folder per fold (candidates.csv + scores.json), ready for pool_scores.py.
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

from scoring import score


def logit(p):
    p = np.clip(p, 1e-4, 1 - 1e-4)
    return np.log(p / (1 - p))


def fit_logistic(X, y, l2=1e-2, iters=100):
    X1 = np.column_stack([X, np.ones(len(X))]); w = np.zeros(X1.shape[1])
    for _ in range(iters):
        q = 1 / (1 + np.exp(-X1 @ w))
        g = X1.T @ (q - y) + l2 * np.r_[w[:-1], 0]
        Hm = (X1 * (q * (1 - q))[:, None]).T @ X1 + l2 * np.diag(np.r_[np.ones(len(w) - 1), 0])
        step = np.linalg.solve(Hm + 1e-9 * np.eye(len(w)), g); w -= step
        if np.abs(step).max() < 1e-8:
            break
    return w


def load(runs, model):
    out = []
    for r in runs:
        rows = list(csv.DictReader(open(Path(r) / "candidates.csv")))
        out.append((r, rows, {(x["il"], x["xl"]): float(x[model]) for x in rows}))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--a-runs", nargs="+", required=True); ap.add_argument("--a-model", required=True)
    ap.add_argument("--b-runs", nargs="+", required=True); ap.add_argument("--b-model", required=True)
    ap.add_argument("--name", default="stack"); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    A, B = load(a.a_runs, a.a_model), load(a.b_runs, a.b_model)
    assert len(A) == len(B), "same folds, same order"
    folds = []
    for (ra, rows, pa), (_, _, pb) in zip(A, B):
        keys = [(x["il"], x["xl"]) for x in rows]
        X = np.column_stack([logit(np.array([pa[k] for k in keys])), logit(np.array([pb[k] for k in keys]))])
        y = np.array([float(x["truth"]) for x in rows])
        folds.append((ra, rows, X, y))
    weights = []
    for k, (ra, rows, X, y) in enumerate(folds):
        Xo = np.concatenate([f[2] for j, f in enumerate(folds) if j != k])
        yo = np.concatenate([f[3] for j, f in enumerate(folds) if j != k])
        w = fit_logistic(Xo, yo); weights.append(w.round(3).tolist())
        p = 1 / (1 + np.exp(-(np.column_stack([X, np.ones(len(X))]) @ w)))
        dst = Path(a.out) / Path(ra).name.replace(a.a_model, a.name); dst.mkdir(parents=True, exist_ok=True)
        s = json.loads((Path(ra) / "scores.json").read_text())
        s["results"] = {a.name: score(p, y, s["C"], s["V"]) | {
            "method": f"logistic stack of {a.a_model} and {a.b_model}, fitted on the other folds",
            "weights_logit_a_logit_b_bias": w.round(4).tolist()}}
        s.pop("thesis_test", None)
        (dst / "scores.json").write_text(json.dumps(s, indent=2))
        with open(dst / "candidates.csv", "w", newline="") as fo:
            wr = csv.DictWriter(fo, fieldnames=list(rows[0].keys()) + [a.name])
            wr.writeheader()
            for x, pv in zip(rows, p):
                wr.writerow(x | {a.name: round(float(pv), 4)})
    print(f"[stack] {len(folds)} folds -> {a.out}; weights (logit {a.a_model}, logit {a.b_model}, bias) per fold: {weights}")


if __name__ == "__main__":
    main()
