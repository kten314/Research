#!/usr/bin/env python3
"""Pool scoring.py outputs across folds and realizations, then rerun the metrics and thesis test.

One fold has only a few test blocks, so the thesis-test CIs are wide. Pooling the per-candidate
tables (candidates.csv) gives one estimate; the bootstrap resamples whole (run, block) groups.

Paired comparison: --ref-runs (same folds/realizations, same wells, same order as --runs) and
--ref-model name the reference, e.g. the map benchmark. The candidates are matched on (run, il, xl);
the report adds the paired differences in Brier and regret with bootstrap CIs, and the relative
thesis regression against that reference (model error minus reference error).

Usage:
  python pool_scores.py --runs scores/model_f0 scores/model_f1 ... --model my_model --out scores/pooled \
      [--ref-runs scores/map_f0 scores/map_f1 ... --ref-model ik_map]
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

from scoring import score, thesis_regression

COVARS = ["log_distance_to_nearest_well", "fault_between_candidate_and_nearest_well",
          "lineament_between_candidate_and_nearest_well", "imaging_damage"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--model", required=True, help="column name of the model in candidates.csv")
    ap.add_argument("--out", required=True)
    ap.add_argument("--ref-runs", nargs="+"); ap.add_argument("--ref-model")
    a = ap.parse_args()
    if bool(a.ref_runs) != bool(a.ref_model):
        raise SystemExit("--ref-runs and --ref-model go together")
    if a.ref_runs and len(a.ref_runs) != len(a.runs):
        raise SystemExit("--ref-runs must list the same number of runs as --runs, in the same order")

    rows, C, V = [], None, None
    for k, r in enumerate(a.runs):
        s = json.loads((Path(r) / "scores.json").read_text())
        C, V = s["C"], s["V"]
        for row in csv.DictReader(open(Path(r) / "candidates.csv")):
            row["group"] = f"{k}:{row['block']}"
            rows.append(row)
    cov = [c for c in COVARS if c in rows[0]]
    y = np.array([float(r["truth"]) for r in rows]); groups = np.array([r["group"] for r in rows])
    out = {"n_runs": len(a.runs), "n_candidates": len(rows), "results": {}, "thesis_test": {}}
    for m in [a.model, "prior", "nearest"]:
        p = np.array([float(r[m]) for r in rows])
        out["results"][m] = score(p, y, C, V)
        out["thesis_test"][m] = thesis_regression((p - y) ** 2, {c: np.array([float(r[c]) for r in rows]) for c in cov}, groups)
    pm = np.array([float(r[a.model]) for r in rows]); pn = np.array([float(r["nearest"]) for r in rows])
    out["thesis_test"][f"{a.model} minus nearest"] = thesis_regression(
        (pm - y) ** 2 - (pn - y) ** 2, {c: np.array([float(r[c]) for r in rows]) for c in cov}, groups)
    if a.ref_runs:
        ref = {}
        for k, r in enumerate(a.ref_runs):
            for row in csv.DictReader(open(Path(r) / "candidates.csv")):
                ref[(k, row["il"], row["xl"])] = float(row[a.ref_model])
        keys = [(int(r["group"].split(":")[0]), r["il"], r["xl"]) for r in rows]
        missing = sum(k not in ref for k in keys)
        if missing:
            raise SystemExit(f"{missing} candidates have no match in --ref-runs (different folds or order?)")
        pr = np.array([ref[k] for k in keys])
        de = (pm - y) ** 2 - (pr - y) ** 2
        ug = np.unique(groups); rng = np.random.default_rng(0); boots_b, boots_r = [], []
        drill_m, drill_r = pm > C / V, pr > C / V
        gain = lambda d: (V * y - C) * d                                   # payoff per candidate
        dpay = gain(drill_m) - gain(drill_r)
        idx = {g: np.nonzero(groups == g)[0] for g in ug}
        for _ in range(1000):
            rows_b = np.concatenate([idx[g] for g in rng.choice(ug, ug.size)])
            boots_b.append(de[rows_b].mean()); boots_r.append(-dpay[rows_b].mean())
        out["paired_vs_reference"] = {
            "reference": a.ref_model, "n_candidates": int(y.size),
            "delta_brier": float(de.mean()), "delta_brier_ci95": [float(x) for x in np.percentile(boots_b, [2.5, 97.5])],
            "delta_regret_per_candidate": float(-dpay.mean()),
            "delta_regret_ci95": [float(x) for x in np.percentile(boots_r, [2.5, 97.5])],
            "reference_scores": score(pr, y, C, V)}
        out["thesis_test"][f"{a.model} minus {a.ref_model}"] = thesis_regression(
            de, {c: np.array([float(r[c]) for r in rows]) for c in cov}, groups)
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "pooled.json").write_text(json.dumps(out, indent=2))
    L = [f"# Pooled scores: {len(a.runs)} runs, {len(rows)} candidates\n",
         "| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |", "|---|---|---|---|---|---|"]
    for m, r in out["results"].items():
        L.append(f"| {m} | {r['brier']:.3f} | {r['ece']:.3f} | {r['auc']:.3f} | {r['top20pct_hit_rate']:.2f} | {r['regret_per_candidate']:.3f} |")
    if "paired_vs_reference" in out:
        pv = out["paired_vs_reference"]; rs = pv["reference_scores"]
        L.append(f"| {pv['reference']} (reference) | {rs['brier']:.3f} | {rs['ece']:.3f} | {rs['auc']:.3f} | "
                 f"{rs['top20pct_hit_rate']:.2f} | {rs['regret_per_candidate']:.3f} |")
        L.append(f"\n**Paired vs {pv['reference']}** ({pv['n_candidates']} candidates; negative = {a.model} better): "
                 f"Δ Brier {pv['delta_brier']:+.4f} [{pv['delta_brier_ci95'][0]:+.4f}, {pv['delta_brier_ci95'][1]:+.4f}], "
                 f"Δ regret/candidate {pv['delta_regret_per_candidate']:+.4f} "
                 f"[{pv['delta_regret_ci95'][0]:+.4f}, {pv['delta_regret_ci95'][1]:+.4f}].")
    L.append("\n## Thesis test (pooled)\nRead `minus nearest` first (model error minus distance-only error; location "
             "effects cancel). Thesis predicts negative fault/imaging coefficients there.\n")
    for m, t in out["thesis_test"].items():
        L.append(f"**{m}** ({t['n_groups']} run-blocks):\n")
        L += [f"- {c}: {v['coef']:+.4f} [{v['ci95'][0]:+.4f}, {v['ci95'][1]:+.4f}]{' *' if v['excludes_zero'] else ''}"
              for c, v in t.items() if isinstance(v, dict)]
        L.append("")
    (Path(a.out) / "report.md").write_text("\n".join(L))
    print(f"[pool] {len(rows)} candidates from {len(a.runs)} runs -> {a.out}/report.md")


if __name__ == "__main__":
    main()
