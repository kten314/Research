#!/usr/bin/env python3
"""REGISTRY #36 (step E): B2' as the secondary variable in collocated cosimulation (volume ranges from B2').

Same as #35's cck35 (Markov-1 collocated simple cokriging of standardized thickness, conditioning by cokriging,
exponential covariance, range by leave-one-block-out CV, rho clipped to [0, 0.95], depth as rk35, 16 realizations)
except the secondary: Z = probit(clip(P, 0.01, 0.99)), P = frozen B2' on the 20-trace candidate lattice over the whole
survey (from experiments/b2grid36.py on Kaggle), bilinearly interpolated to every trace and standardized over the grid.
rho = corr(well thickness, out-of-fold Z), the out-of-fold Z coming from B2' conditioned only on the wells outside the
well's CV block and its buffer.

  python experiments/ccs36.py decode B64_FILE SURVEY              -> /tmp/ccs36/b2_{SURVEY}.npz
  python experiments/ccs36.py fit SURVEY WELLSET TAG FOLD
  python experiments/ccs36.py all SURVEY WELLSET
  python experiments/ccs36.py gate                                -> /tmp/ccs36/gate36.json
"""
import base64, json, sys, time, zlib
from pathlib import Path
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.special import ndtri, ndtr

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import riv35 as R

WORK = Path("/tmp/ccs36"); NAME = "ccs36"


def decode(path, survey):
    z = zlib.decompress(base64.b64decode(open(path).read().strip()))
    n = int.from_bytes(z[:4], "big"); head = json.loads(z[4:4 + n]); off = 4 + n
    nl = head["lattice"][0]; out = {}
    for key, ncv in head["runs"]:
        d = np.frombuffer(z[off:off + nl], np.uint8).astype(np.int64); off += nl
        g = np.cumsum(d) % 256; cv = np.frombuffer(z[off:off + ncv], np.uint8).copy(); off += ncv
        assert g.max() <= 254, key
        out[key.replace("/", "__") + "__g"] = g.astype(np.uint8); out[key.replace("/", "__") + "__cv"] = cv
    assert off == len(z)
    WORK.mkdir(exist_ok=True); np.savez(WORK / f"b2_{survey}.npz", lattice=np.array(head["lattice"]), **out)
    print("DECODE36", survey, len(head["runs"]), "runs; lattice", head["lattice"], flush=True)


def probit(p):
    return ndtri(np.clip(p, 0.01, 0.99))


def secondary(Rn, survey, wellset, tag, fold):
    """Z on every trace (bilinear from the lattice) and out-of-fold Z at the wells (NaN where none)."""
    B = np.load(WORK / f"b2_{survey}.npz"); key = f"{wellset}__{tag}_f{fold}"
    n_il, n_xl = Rn["G"].shape[:2]; sp = Rn["dec"]["candidate_spacing_traces"]
    li, lx = np.arange(sp // 2, n_il, sp), np.arange(sp // 2, n_xl, sp)
    assert len(li) * len(lx) == int(B["lattice"][0]), (len(li), len(lx), B["lattice"])
    P = B[key + "__g"].astype(float).reshape(len(li), len(lx)) / 254              # lattice sorted by (il, xl)
    f = RegularGridInterpolator((li, lx), probit(P), bounds_error=False, fill_value=None)
    ii, xx = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij")
    Zg = f(np.column_stack([np.clip(ii.ravel(), li[0], li[-1]), np.clip(xx.ravel(), lx[0], lx[-1])])).reshape(n_il, n_xl)
    cv = B[key + "__cv"]; assert len(cv) == len(Rn["xy"]), (len(cv), len(Rn["xy"]))
    Zw = np.where(cv == 255, np.nan, probit(cv.astype(float) / 254))
    return Zg, Zw


def fit(s, wellset, tag, fold):
    fold = int(fold); Rn = R.load_run(s, wellset, tag, fold); bench = Path(Rn["d"]["bench"])
    rng = np.random.default_rng([36, fold, R.COUNTS[R.TAGS.index(tag)], 0 if s == "parihaka" else 1, 0 if wellset == "random" else 1])
    t0 = time.time(); xy, H = Rn["xy"], Rn["H"]; v = Rn["ind"].sum(1).astype(float); n_il, n_xl = Rn["G"].shape[:2]
    Zg, Zw = secondary(Rn, s, wellset, tag, fold)
    ms, ss = float(Zg.mean()), float(Zg.std()) or 1.0
    Z = (Zg - ms) / ss; Zwo = (Zw - ms) / ss; ok = np.isfinite(Zwo)
    rho = float(np.corrcoef(v[ok], Zwo[ok])[0, 1]) if ok.sum() >= 4 and v[ok].std() > 0 and Zwo[ok].std() > 0 else 0.0
    rho = float(np.clip(np.nan_to_num(rho), 0.0, 0.95)); mt, st = float(v.mean()), float(v.std()) or 1.0
    # range by block CV of the collocated cokriging estimate (secondary at held-out wells = out-of-fold Z)
    errs = {r: [] for r in R.RANGES}
    for ho, tr in Rn["folds"]:
        if len(tr) < 3:
            continue
        m2, sd2 = float(v[tr].mean()), float(v[tr].std()) or 1.0; zh = np.nan_to_num(Zwo[ho])
        for r in R.RANGES:
            W, q = R.sk_weights(xy[tr], xy[ho], r, R.NUGGET); c, mu, var = R.cck_coef(q, rho)
            errs[r].extend(((m2 + sd2 * (c * (W @ ((v[tr] - m2) / sd2)) + mu * zh) - v[ho]) ** 2).tolist())
    r = min((k for k in errs if errs[k]), key=lambda k: np.mean(errs[k])) if any(errs.values()) else 800
    P = {}
    for ho, tr in Rn["folds"]:
        if len(tr) < 3:
            continue
        m2, sd2 = float(v[tr].mean()), float(v[tr].std()) or 1.0
        W, q = R.sk_weights(xy[tr], xy[ho], r, R.NUGGET); c, mu, var = R.cck_coef(q, rho)
        mean = m2 + sd2 * (c * (W @ ((v[tr] - m2) / sd2)) + mu * np.nan_to_num(Zwo[ho])); sd = sd2 * np.sqrt(var) + 1e-6
        for j, k in enumerate(ho):
            P[int(k)] = float(1 - ndtr((H - 0.5 - mean[j]) / sd[j]))
    ii, xx = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij"); tg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float)
    W, q = R.sk_weights(xy, tg, r, R.NUGGET, R.sk_solve(xy, r, R.NUGGET)); c, mu, var = R.cck_coef(q, rho)
    Yw = (v - mt) / st; Ystar = c * (W @ Yw) + mu * Z.ravel(); il, xl = xy[:, 0].astype(int), xy[:, 1].astype(int)
    zc, zinfo = R.depth_model(Rn); fields = []
    for _ in range(R.N_REAL):
        Yu = R.gaussian_field(rng, (n_il, n_xl), r, R.NUGGET)
        Zu = rho * Yu + np.sqrt(1 - rho ** 2) * rng.standard_normal((n_il, n_xl)).astype(np.float32)
        fields.append((mt + st * (Ystar + Yu.ravel() - (c * (W @ Yu[il, xl]) + mu * Zu.ravel()))).reshape(n_il, n_xl))
    rd = WORK / "real" / f"{s}_{wellset}_{tag}_f{fold}"; rd.mkdir(parents=True, exist_ok=True)
    R.realize(Rn, rd, fields, zc)
    res = R.score(Rn, NAME, fold, tag, bench / "scores" / f"{NAME}_{tag}_f{fold}", realizations=rd)
    import shutil; shutil.rmtree(rd, ignore_errors=True)
    yw = (v >= H).astype(int)
    info = {"rho": rho, "n_oof": int(ok.sum()), "range": r, "cv_mse": float(np.mean(errs[r])) if errs.get(r) else None, "depth": zinfo,
            "cv_brier_success": float(np.mean([(P[j] - yw[j]) ** 2 for j in P])) if P else None, "runtime_s": round(time.time() - t0, 1),
            "secondary": "probit(B2' P), lattice -> bilinear, standardized over grid"}
    cvdir = WORK / "cv" / wellset / s; cvdir.mkdir(parents=True, exist_ok=True); (cvdir / f"{NAME}_{tag}_f{fold}.json").write_text(json.dumps(info, indent=1))
    print(f"CCS36 {s} {wellset} {tag} f{fold}: Brier {res['brier']:.3f} AUC {res['auc']:.3f} rho {rho:.2f} (n_oof {int(ok.sum())}) range {r} {info['runtime_s']}s", flush=True)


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
        for ref in ("ik_mapblk", "cck35"):
            for sv in bench:
                j = gates.pool(sv, NAME, gates.COUNTS, ref)["joint"]
                r["joint"][f"{sv}_vs_{ref}"] = {"crps": j[NAME]["mean_crps"], "ref_crps": j[ref]["mean_crps"], "d": j["delta_crps"], "ci": j["delta_crps_ci95"],
                                                 "cov80": j[NAME]["coverage_80"], "ref_cov80": j[ref]["coverage_80"],
                                                 "by_count": {}}
                for n in gates.COUNTS:
                    jn = gates.pool(sv, NAME, (n,), ref)["joint"]
                    r["joint"][f"{sv}_vs_{ref}"]["by_count"][n] = {"d": jn["delta_crps"], "ci": jn["delta_crps_ci95"], "crps": jn[NAME]["mean_crps"], "ref_crps": jn[ref]["mean_crps"]}
        for ref in ("ik_mapblk", "pfn23"):
            r["brier"][ref] = gates.table(NAME, ref)
        res[ws] = r
    gates.BENCH = rnd
    hyp = {ws: {"f3_sig_better_than_ik": res[ws]["joint"]["f3_vs_ik_mapblk"]["ci"][1] < 0,
                "parihaka_not_sig_worse_than_ik": res[ws]["joint"]["parihaka_vs_ik_mapblk"]["ci"][0] <= 0} for ws in res}
    res["hypothesis"] = hyp | {"supported": all(h["f3_sig_better_than_ik"] and h["parihaka_not_sig_worse_than_ik"] for h in hyp.values())}
    WORK.mkdir(exist_ok=True); (WORK / "gate36.json").write_text(json.dumps(res, indent=1, default=float))
    for ws in ("random", "campaign"):
        for k, j in res[ws]["joint"].items():
            print(f"JOINT36 {ws:8s} {k:24s} CRPS {j['crps']:.2f} vs {j['ref_crps']:.2f} d {j['d']:+.2f} [{j['ci'][0]:+.2f}, {j['ci'][1]:+.2f}] cov80 {j['cov80']:.2f} vs {j['ref_cov80']:.2f} | "
                  + " ".join(f"n{n} {b['d']:+.2f}[{b['ci'][0]:+.2f},{b['ci'][1]:+.2f}]" for n, b in j["by_count"].items()), flush=True)
        for ref, t in res[ws]["brier"].items():
            for sv in t:
                print(f"BRIER36 {ws:8s} {sv:8s} vs {ref:9s} " + " ".join(f"n{n} {c['brier']:.3f}/{c['ref_brier']:.3f} {c['delta']:+.3f}{'*' if c['sig_better'] or c['sig_worse'] else ''}" for n, c in t[sv].items()), flush=True)
    print("HYP36", json.dumps(res["hypothesis"]), flush=True)


if __name__ == "__main__":
    {"decode": decode, "fit": fit, "all": all_runs, "gate": gate}[sys.argv[1]](*sys.argv[2:])
