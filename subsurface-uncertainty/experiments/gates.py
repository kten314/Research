#!/usr/bin/env python3
"""Gate evaluation for REGISTRY #25 (C0) and #26 (C1), written before either result exists.

  python experiments/gates.py c0      # Gate C0: B2'' (pfn25) vs ik_mapblk and B2' (pfn23); hypothesis test (c); encoder choice
  python experiments/gates.py c1 ENC  # Gate C1: generator (c26) vs ik_mapblk (joint CRPS, pooled per survey) and vs encoder ENC (Brier)

Every comparison is pool_scores.py's paired block bootstrap (as #20-#24). 'Significantly worse' = the 95% CI of
Delta (model - reference) lies entirely above 0; 'significantly better' = entirely below 0.
Encoder rule when C0 (c) fails ("the better of B2'/B2'' on (a)/(b)", operationalised here before any result):
fewer survey x count cells significantly worse than ik_mapblk; tie -> lower mean Brier over the 8 cells; tie -> B2'.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BENCH = {"parihaka": "/tmp/ikpar_map", "f3": "/tmp/f3/bench"}
COUNTS = (5, 15, 40, 300)
DIR = {"ik_mapblk": "mapblk"}                                    # score folder prefix when it differs from the model name


def runs(survey, model, counts):
    return [f"{BENCH[survey]}/scores/{DIR.get(model, model)}_n{n}_f{f}" for n in counts for f in range(4)]


def pool(survey, model, counts, ref=None):
    out = Path(f"/tmp/gates/{survey}_{model}_{'-'.join(map(str, counts))}_vs_{ref}")
    cmd = [sys.executable, str(ROOT / "pool_scores.py"), "--runs", *runs(survey, model, counts), "--model", model, "--out", str(out)]
    if ref:
        cmd += ["--ref-runs", *runs(survey, ref, counts), "--ref-model", ref]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-2000:])
    return json.loads((out / "pooled.json").read_text())


def paired(survey, model, n, ref):
    j = pool(survey, model, (n,), ref); pv = j["paired_vs_reference"]
    lo, hi = pv["delta_brier_ci95"]
    return {"brier": j["results"][model]["brier"], "ref_brier": pv["reference_scores"]["brier"], "delta": pv["delta_brier"], "ci": [lo, hi],
            "sig_worse": lo > 0, "sig_better": hi < 0, "delta_regret": pv["delta_regret_per_candidate"], "regret_ci": pv["delta_regret_ci95"]}


def success_excess(model, n=300, survey="parihaka"):
    """#24 D2 measure: summed (p_model - y)^2 - (p_ik - y)^2 over true successes, all folds."""
    tot = 0.0
    for f in range(4):
        a = pd.read_csv(f"{BENCH[survey]}/scores/{DIR.get(model, model)}_n{n}_f{f}/candidates.csv")
        b = pd.read_csv(f"{BENCH[survey]}/scores/mapblk_n{n}_f{f}/candidates.csv")
        m = a.merge(b[["il", "xl", "ik_mapblk"]], on=["il", "xl"]); s = m[m.truth == 1]
        tot += float(((s[model] - s.truth) ** 2 - (s.ik_mapblk - s.truth) ** 2).sum())
    return tot


def table(model, ref):
    return {s: {n: paired(s, model, n, ref) for n in COUNTS} for s in BENCH}


def c0():
    vs_ik = table("pfn25", "ik_mapblk"); vs_b2 = table("pfn25", "pfn23"); vs_b1 = table("pfn25", "pfn20"); b2_vs_ik = table("pfn23", "ik_mapblk")
    a = not any(c["sig_worse"] for s in vs_ik.values() for c in s.values())
    b = not any(c["sig_worse"] for c in vs_b2["f3"].values())
    gap_new, gap_old = vs_ik["parihaka"][300]["delta"], b2_vs_ik["parihaka"][300]["delta"]
    ex_new, ex_old = success_excess("pfn25"), success_excess("pfn23")
    c_gap, c_ex = gap_new <= gap_old / 2, ex_new <= 0.7 * ex_old
    passed = a and b and c_gap and c_ex
    if passed:
        enc = "pfn25"
    else:
        def rank(t):
            cells = [c for s in t.values() for c in s.values()]
            return (sum(c["sig_worse"] for c in cells), float(np.mean([c["brier"] for c in cells])))
        enc = "pfn25" if rank(vs_ik) < rank(b2_vs_ik) else "pfn23"
    res = {"vs_ik_mapblk": vs_ik, "vs_B2prime": vs_b2, "vs_B1": vs_b1, "B2prime_vs_ik": b2_vs_ik,
           "gate": {"a_not_worse_than_kriging": a, "b_f3_not_worse_than_B2prime": b,
                    "c_gap": {"B2prime": gap_old, "B2dprime": gap_new, "needed": gap_old / 2, "pass": c_gap},
                    "c_success_excess": {"B2prime": ex_old, "B2dprime": ex_new, "reduction": 1 - ex_new / ex_old if ex_old else None, "pass": c_ex},
                    "pass": passed, "encoder_for_C1": enc}}
    return res


def c1(enc):
    joint = {s: pool(s, "c26", COUNTS, "ik_mapblk").get("joint") for s in BENCH}
    per_count_joint = {s: {n: pool(s, "c26", (n,), "ik_mapblk").get("joint") for n in COUNTS} for s in BENCH}
    vs_enc = table("c26", enc); vs_ik = table("c26", "ik_mapblk")
    sig = {s: (j["delta_crps_ci95"][1] < 0, j["delta_crps_ci95"][0] > 0) for s, j in joint.items()}   # (better, worse)
    a = any(b for b, _ in sig.values()) and not any(w for _, w in sig.values())
    b = not any(c["sig_worse"] for s in vs_enc.values() for c in s.values())
    return {"joint_pooled": joint, "joint_by_count": per_count_joint, "vs_encoder": vs_enc, "vs_ik_mapblk": vs_ik,
            "gate": {"a_joint_crps": {s: {"better": bb, "worse": ww} for s, (bb, ww) in sig.items()}, "a_pass": a, "b_pass": b, "pass": a and b}}


def c27():
    """Gate #27 (S): Parihaka significantly better than B2' in >= 1 count; not significantly worse than B2' in any of the 8 cells;
    not significantly worse than ik_mapblk in any cell. R and K reported the same way."""
    res = {}
    for v in ("tta27s", "tta27r", "tta27k"):
        vb, vk = table(v, "pfn23"), table(v, "ik_mapblk")
        res[v] = {"vs_B2prime": vb, "vs_ik_mapblk": vk,
                  "a": any(c["sig_better"] for c in vb["parihaka"].values()),
                  "b": not any(c["sig_worse"] for s in vb.values() for c in s.values()),
                  "c": not any(c["sig_worse"] for s in vk.values() for c in s.values())}
        res[v]["pass"] = res[v]["a"] and res[v]["b"] and res[v]["c"]
    res["gate_27_S_pass"] = res["tta27s"]["pass"]
    return res


def show(res):
    def walk(d, ind=""):
        for k, v in d.items():
            if isinstance(v, dict) and set(v) >= {"delta", "ci"}:
                print(f"{ind}{k}: Brier {v['brier']:.3f} vs {v['ref_brier']:.3f}  Δ {v['delta']:+.4f} [{v['ci'][0]:+.4f}, {v['ci'][1]:+.4f}]"
                      + ("  WORSE" if v["sig_worse"] else "  BETTER" if v["sig_better"] else ""))
            elif isinstance(v, dict):
                print(f"{ind}{k}:"); walk(v, ind + "  ")
            else:
                print(f"{ind}{k}: {v}")
    walk(res)


if __name__ == "__main__":
    res = c0() if sys.argv[1] == "c0" else c27() if sys.argv[1] == "c27" else c1(sys.argv[2])
    Path("/tmp/gates").mkdir(exist_ok=True); json.dump(res, open(f"/tmp/gates/gate_{sys.argv[1]}.json", "w"), indent=1, default=float); show(res)
