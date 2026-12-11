#!/usr/bin/env python3
"""REGISTRY #37 (step E'): #36 (ccs36) with the spread calibrated on the training wells.

Identical to ccs36 (same secondary, rho, range, depth, 16 realizations and the same seeds) except each realization is
mean + s * (simulated residual). s comes from the fold's training wells only: in #36's leave-one-block-out CV at the
chosen range, z = (thickness - cokriging mean) / cokriging SD at each held-out well; s = q80(|z|) / 1.2816, clipped to
[1, 4]; s = 1 if fewer than 5 held-out wells.

  python experiments/ccs37.py fit SURVEY WELLSET TAG FOLD
  python experiments/ccs37.py all SURVEY WELLSET
  python experiments/ccs37.py gate                                -> /tmp/ccs37/gate37.json
Needs /tmp/ccs36/b2_{survey}.npz (python experiments/ccs36.py decode runs/ccs36/b2grid36_{survey}.b64 SURVEY).
"""
import json, shutil, sys, time
from pathlib import Path
import numpy as np
from scipy.special import ndtr

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import riv35 as R
import ccs36 as C

WORK = Path("/tmp/ccs37"); NAME = "ccs37"; Q80 = 1.2815515655446004


def fit(s, wellset, tag, fold):
    fold = int(fold); Rn = R.load_run(s, wellset, tag, fold); bench = Path(Rn["d"]["bench"])
    # same seed as ccs36, so realizations differ from #36 only by the factor s
    rng = np.random.default_rng([36, fold, R.COUNTS[R.TAGS.index(tag)], 0 if s == "parihaka" else 1, 0 if wellset == "random" else 1])
    t0 = time.time(); xy, H = Rn["xy"], Rn["H"]; v = Rn["ind"].sum(1).astype(float); n_il, n_xl = Rn["G"].shape[:2]
    Zg, Zw = C.secondary(Rn, s, wellset, tag, fold)
    ms, ss = float(Zg.mean()), float(Zg.std()) or 1.0
    Z = (Zg - ms) / ss; Zwo = (Zw - ms) / ss; ok = np.isfinite(Zwo)
    rho = float(np.corrcoef(v[ok], Zwo[ok])[0, 1]) if ok.sum() >= 4 and v[ok].std() > 0 and Zwo[ok].std() > 0 else 0.0
    rho = float(np.clip(np.nan_to_num(rho), 0.0, 0.95)); mt, st = float(v.mean()), float(v.std()) or 1.0
    errs = {r: [] for r in R.RANGES}
    for ho, tr in Rn["folds"]:
        if len(tr) < 3:
            continue
        m2, sd2 = float(v[tr].mean()), float(v[tr].std()) or 1.0; zh = np.nan_to_num(Zwo[ho])
        for r in R.RANGES:
            W, q = R.sk_weights(xy[tr], xy[ho], r, R.NUGGET); c, mu, var = R.cck_coef(q, rho)
            errs[r].extend(((m2 + sd2 * (c * (W @ ((v[tr] - m2) / sd2)) + mu * zh) - v[ho]) ** 2).tolist())
    r = min((k for k in errs if errs[k]), key=lambda k: np.mean(errs[k])) if any(errs.values()) else 800
    # standardized CV errors at the chosen range -> spread factor s
    zs = []
    for ho, tr in Rn["folds"]:
        if len(tr) < 3:
            continue
        m2, sd2 = float(v[tr].mean()), float(v[tr].std()) or 1.0
        W, q = R.sk_weights(xy[tr], xy[ho], r, R.NUGGET); c, mu, var = R.cck_coef(q, rho)
        mean = m2 + sd2 * (c * (W @ ((v[tr] - m2) / sd2)) + mu * np.nan_to_num(Zwo[ho])); sd = sd2 * np.sqrt(var) + 1e-6
        zs.extend(((v[ho] - mean) / sd).tolist())
    zs = np.asarray(zs, float)
    sfac = float(np.clip(np.quantile(np.abs(zs), 0.8) / Q80, 1.0, 4.0)) if len(zs) >= 5 else 1.0
    ii, xx = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij"); tg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float)
    W, q = R.sk_weights(xy, tg, r, R.NUGGET, R.sk_solve(xy, r, R.NUGGET)); c, mu, var = R.cck_coef(q, rho)
    Yw = (v - mt) / st; Ystar = c * (W @ Yw) + mu * Z.ravel(); il, xl = xy[:, 0].astype(int), xy[:, 1].astype(int)
    zc, zinfo = R.depth_model(Rn); fields = []
    for _ in range(R.N_REAL):
        Yu = R.gaussian_field(rng, (n_il, n_xl), r, R.NUGGET)
        Zu = rho * Yu + np.sqrt(1 - rho ** 2) * rng.standard_normal((n_il, n_xl)).astype(np.float32)
        resid = Yu.ravel() - (c * (W @ Yu[il, xl]) + mu * Zu.ravel())
        fields.append((mt + st * (Ystar + sfac * resid)).reshape(n_il, n_xl))
    rd = WORK / "real" / f"{s}_{wellset}_{tag}_f{fold}"; rd.mkdir(parents=True, exist_ok=True)
    R.realize(Rn, rd, fields, zc)
    res = R.score(Rn, NAME, fold, tag, bench / "scores" / f"{NAME}_{tag}_f{fold}", realizations=rd)
    shutil.rmtree(rd, ignore_errors=True)
    info = {"rho": rho, "n_oof": int(ok.sum()), "range": r, "s": sfac, "n_cv_z": int(len(zs)),
            "q80_abs_z": float(np.quantile(np.abs(zs), 0.8)) if len(zs) else None, "depth": zinfo, "runtime_s": round(time.time() - t0, 1)}
    cvdir = WORK / "cv" / wellset / s; cvdir.mkdir(parents=True, exist_ok=True); (cvdir / f"{NAME}_{tag}_f{fold}.json").write_text(json.dumps(info, indent=1))
    print(f"CCS37 {s} {wellset} {tag} f{fold}: Brier {res['brier']:.3f} AUC {res['auc']:.3f} rho {rho:.2f} range {r} s {sfac:.2f} (n_z {len(zs)}) {info['runtime_s']}s", flush=True)


def all_runs(s, wellset):
    bench = Path(R.D(s, wellset)["bench"])
    for tag in R.TAGS:
        for f in range(4):
            if (WORK / "cv" / wellset / s / f"{NAME}_{tag}_f{f}.json").exists() and (bench / "scores" / f"{NAME}_{tag}_f{f}" / "scores.json").exists():
                continue
            fit(s, wellset, tag, f)


def gate():
    import gates
    rnd = dict(gates.BENCH); camp = {k: f"/tmp/camp34/{k}" for k in rnd}; res = {}
    for ws, bench in (("random", rnd), ("campaign", camp)):
        gates.BENCH = bench; r = {"joint": {}, "brier": {}}
        for ref in ("ik_mapblk", "ccs36"):
            for sv in bench:
                j = gates.pool(sv, NAME, gates.COUNTS, ref)["joint"]
                r["joint"][f"{sv}_vs_{ref}"] = {"crps": j[NAME]["mean_crps"], "ref_crps": j[ref]["mean_crps"], "d": j["delta_crps"], "ci": j["delta_crps_ci95"],
                                                 "cov80": j[NAME]["coverage_80"], "ref_cov80": j[ref]["coverage_80"], "by_count": {}}
                for n in gates.COUNTS:
                    jn = gates.pool(sv, NAME, (n,), ref)["joint"]
                    r["joint"][f"{sv}_vs_{ref}"]["by_count"][n] = {"d": jn["delta_crps"], "ci": jn["delta_crps_ci95"], "cov80": jn[NAME]["coverage_80"]}
        for ref in ("ik_mapblk", "pfn23"):
            r["brier"][ref] = gates.table(NAME, ref)
        res[ws] = r
    gates.BENCH = rnd
    cells = {f"{ws}_{sv}": res[ws]["joint"][f"{sv}_vs_ik_mapblk"] for ws in ("random", "campaign") for sv in rnd}
    prim = {k: {"cov80_ge_0.60": j["cov80"] >= 0.60, "not_sig_worse_than_ik": j["ci"][0] <= 0} for k, j in cells.items()}
    s_all = [json.loads(p.read_text())["s"] for p in (WORK / "cv").rglob(f"{NAME}_*.json")]
    res["primary"] = prim | {"works": all(all(v.values()) for v in prim.values())}
    res["hyp36_retest"] = {ws: res[ws]["joint"]["f3_vs_ik_mapblk"]["ci"][1] < 0 for ws in ("random", "campaign")}
    res["s"] = {"n": len(s_all), "min": min(s_all), "median": float(np.median(s_all)), "max": max(s_all), "share_eq_1": float(np.mean(np.isclose(s_all, 1.0)))}
    WORK.mkdir(exist_ok=True); (WORK / "gate37.json").write_text(json.dumps(res, indent=1, default=float))
    for ws in ("random", "campaign"):
        for k, j in res[ws]["joint"].items():
            print(f"JOINT37 {ws:8s} {k:24s} CRPS {j['crps']:.2f} vs {j['ref_crps']:.2f} d {j['d']:+.2f} [{j['ci'][0]:+.2f}, {j['ci'][1]:+.2f}] cov80 {j['cov80']:.2f} vs {j['ref_cov80']:.2f} | "
                  + " ".join(f"n{n} {b['d']:+.2f}[{b['ci'][0]:+.2f},{b['ci'][1]:+.2f}] c{b['cov80']:.2f}" for n, b in j["by_count"].items()), flush=True)
        for ref, t in res[ws]["brier"].items():
            for sv in t:
                print(f"BRIER37 {ws:8s} {sv:8s} vs {ref:9s} " + " ".join(f"n{n} {c['brier']:.3f}/{c['ref_brier']:.3f} {c['delta']:+.3f}{'*' if c['sig_better'] or c['sig_worse'] else ''}" for n, c in t[sv].items()), flush=True)
    print("S37", json.dumps(res["s"]), flush=True)
    print("PRIMARY37", json.dumps(res["primary"]), flush=True)
    print("HYP36_RETEST", json.dumps(res["hyp36_retest"]), flush=True)


if __name__ == "__main__":
    {"fit": fit, "all": all_runs, "gate": gate}[sys.argv[1]](*sys.argv[2:])
