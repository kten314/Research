#!/usr/bin/env python3
"""REGISTRY #39: #38 plus cell declustering of the well thickness distribution (ccs39 / ik39).

Weights: square cells of size c (12 sizes, 25 traces .. half the longer side, geometric), 4 origins each, weight ~ 1 / wells
in the cell; c minimizing the declustered mean; equal weights if none lowers it. Weighted plotting positions; tails as #38.

(#38 text follows.) Normal-score transform (zero spike included) for the thickness realizations.

Arms: ccs38 = #36's B2'-driven collocated cosimulation run on normal scores; ik38 = the same with rho = 0 (simple
kriging SGS with the transform, no seismic). Everything else as ccs36 (secondary, rho rule, range CV, depth model,
one interval per column, 16 realizations, same seeds).

Transform (training wells only): y = Phi^-1(p), p = (rank - 0.5) / n, ties (the zero spike) at their mean rank.
Back-transform of a realization value y: u = Phi(y); between the first and last plotting positions, linear
interpolation of the sorted well thicknesses; below the first, 0 if the lowest well thickness is 0, else linear from
(0, 0); above the last, linear to 1.25 x max well thickness at u = 1.

  python experiments/ccs39.py fit ARM SURVEY WELLSET TAG FOLD      ARM in {ccs39, ik39}
  python experiments/ccs39.py all ARM SURVEY WELLSET
  python experiments/ccs39.py gate                                 -> /tmp/ccs39/gate39.json
Needs /tmp/ccs36/b2_{survey}.npz (experiments/ccs36.py decode).
"""
import json, shutil, sys, time
from pathlib import Path
import numpy as np
from scipy.special import ndtr, ndtri
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import riv35 as R
import ccs36 as C

WORK = Path("/tmp/ccs39"); ARMS = ("ccs39", "ik39")


def decluster(xy, v, shape):
    n = len(v)
    if n < 3:
        return np.ones(n) / n, None
    sizes = np.geomspace(25, max(shape) / 2, 12); best = (float(v.mean()), None, np.ones(n) / n)
    for c in sizes:
        w = np.zeros(n)
        for o in (0, 0.25, 0.5, 0.75):
            cell = np.floor((xy + o * c) / c).astype(np.int64); key = cell[:, 0] * 1_000_003 + cell[:, 1]
            _, inv, cnt = np.unique(key, return_inverse=True, return_counts=True); w += 1.0 / cnt[inv]
        w /= w.sum(); m = float((w * v).sum())
        if m < best[0] - 1e-12:
            best = (m, float(c), w)
    return best[2], best[1]


def positions(v, w):
    """Weighted plotting position of each well (ties share the midpoint of their weight span)."""
    v = np.asarray(v, float); w = np.asarray(w, float) / np.sum(w); p = np.empty(len(v))
    for val in np.unique(v):
        m = v == val; below = w[v < val].sum(); p[m] = below + w[m].sum() / 2
    return p


def nscore(v, w):
    return ndtri(np.clip(positions(v, w), 1e-6, 1 - 1e-6))


def back(y, v, w):
    v = np.asarray(v, float); p = positions(v, w); o = np.lexsort((p, v)); vs, pp = v[o], p[o]
    pp, k = np.unique(pp, return_index=True); vs = vs[k]
    u = ndtr(np.asarray(y, float)); t = np.interp(u, pp, vs)
    lo = u < pp[0]; hi = u > pp[-1]
    t[lo] = 0.0 if vs[0] <= 0 else vs[0] * u[lo] / pp[0]
    top = 1.25 * vs[-1]; t[hi] = vs[-1] + (top - vs[-1]) * (u[hi] - pp[-1]) / (1 - pp[-1])
    return t


def fit(arm, s, wellset, tag, fold):
    assert arm in ARMS
    fold = int(fold); Rn = R.load_run(s, wellset, tag, fold); bench = Path(Rn["d"]["bench"])
    rng = np.random.default_rng([36, fold, R.COUNTS[R.TAGS.index(tag)], 0 if s == "parihaka" else 1, 0 if wellset == "random" else 1])
    t0 = time.time(); xy, H = Rn["xy"], Rn["H"]; v = Rn["ind"].sum(1).astype(float); n_il, n_xl = Rn["G"].shape[:2]
    wts, csize = decluster(xy, v, (n_il, n_xl)); y = nscore(v, wts)
    Zg, Zw = C.secondary(Rn, s, wellset, tag, fold)
    ms, ss = float(Zg.mean()), float(Zg.std()) or 1.0
    Z = (Zg - ms) / ss; Zwo = (Zw - ms) / ss; ok = np.isfinite(Zwo)
    rho = 0.0
    if arm == "ccs39" and ok.sum() >= 4 and y[ok].std() > 0 and Zwo[ok].std() > 0:
        rho = float(np.clip(np.nan_to_num(np.corrcoef(y[ok], Zwo[ok])[0, 1]), 0.0, 0.95))
    errs = {r: [] for r in R.RANGES}
    for ho, tr in Rn["folds"]:
        if len(tr) < 3:
            continue
        zh = np.nan_to_num(Zwo[ho])
        for r in R.RANGES:
            W, q = R.sk_weights(xy[tr], xy[ho], r, R.NUGGET); c, mu, var = R.cck_coef(q, rho)
            errs[r].extend(((c * (W @ y[tr]) + mu * zh - y[ho]) ** 2).tolist())
    r = min((k for k in errs if errs[k]), key=lambda k: np.mean(errs[k])) if any(errs.values()) else 800
    ii, xx = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij"); tg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float)
    W, q = R.sk_weights(xy, tg, r, R.NUGGET, R.sk_solve(xy, r, R.NUGGET)); c, mu, var = R.cck_coef(q, rho)
    Ystar = c * (W @ y) + mu * Z.ravel(); il, xl = xy[:, 0].astype(int), xy[:, 1].astype(int)
    zc, zinfo = R.depth_model(Rn); fields = []
    for _ in range(R.N_REAL):
        Yu = R.gaussian_field(rng, (n_il, n_xl), r, R.NUGGET)
        Zu = rho * Yu + np.sqrt(1 - rho ** 2) * rng.standard_normal((n_il, n_xl)).astype(np.float32)
        Ys = Ystar + Yu.ravel() - (c * (W @ Yu[il, xl]) + mu * Zu.ravel())
        fields.append(back(Ys, v, wts).reshape(n_il, n_xl))
    rd = WORK / "real" / f"{arm}_{s}_{wellset}_{tag}_f{fold}"; rd.mkdir(parents=True, exist_ok=True)
    R.realize(Rn, rd, fields, zc)
    res = R.score(Rn, arm, fold, tag, bench / "scores" / f"{arm}_{tag}_f{fold}", realizations=rd)
    shutil.rmtree(rd, ignore_errors=True)
    frac0 = float(np.mean([(f <= 0).mean() for f in fields]))
    info = {"arm": arm, "rho": rho, "n_oof": int(ok.sum()), "range": r, "well_zero_frac": float((v <= 0).mean()), "real_zero_frac": frac0, "decluster_cell": csize, "w_max_over_mean": float(wts.max() * len(wts)), "mean_plain": float(v.mean()), "mean_declustered": float((wts * v).sum()),
            "depth": zinfo, "runtime_s": round(time.time() - t0, 1)}
    cvdir = WORK / "cv" / wellset / s; cvdir.mkdir(parents=True, exist_ok=True); (cvdir / f"{arm}_{tag}_f{fold}.json").write_text(json.dumps(info, indent=1))
    print(f"CCS39 {arm} {s} {wellset} {tag} f{fold}: Brier {res['brier']:.3f} AUC {res['auc']:.3f} rho {rho:.2f} range {r} "
          f"zero wells {info['well_zero_frac']:.2f} real {frac0:.2f} cell {csize} mean {info['mean_plain']:.1f}->{info['mean_declustered']:.1f} {info['runtime_s']}s", flush=True)


def all_runs(arm, s, wellset):
    bench = Path(R.D(s, wellset)["bench"])
    for tag in R.TAGS:
        for f in range(4):
            if (WORK / "cv" / wellset / s / f"{arm}_{tag}_f{f}.json").exists() and (bench / "scores" / f"{arm}_{tag}_f{f}" / "scores.json").exists():
                continue
            fit(arm, s, wellset, tag, f)


def sides(bench, name):
    lo = hi = n = 0
    for p in Path(bench).glob(f"scores/{name}_n*_f*/scores.json"):
        rr = json.loads(p.read_text())["results"]; key = name if name in rr else [k for k in rr if "joint" in rr[k] and k not in ("prior", "nearest", "oracle")][0]
        j = rr[key]["joint"]
        t, a, b = (np.array(j[k]) for k in ("truth", "p10", "p90"))
        lo += int((t < a).sum()); hi += int((t > b).sum()); n += len(t)
    return {"below_p10": lo / max(n, 1), "above_p90": hi / max(n, 1), "n": n}


def gate():
    import gates
    rnd = dict(gates.BENCH); camp = {k: f"/tmp/camp34/{k}" for k in rnd}; res = {}
    pairs = [("ccs39", "ik_mapblk"), ("ik39", "ik_mapblk"), ("ik39", "ik38"), ("ccs39", "ccs38"), ("ccs39", "ik39")]
    for ws, bench in (("random", rnd), ("campaign", camp)):
        gates.BENCH = bench; r = {"joint": {}, "brier": {}, "sides": {}}
        for name, ref in pairs:
            for sv in bench:
                j = gates.pool(sv, name, gates.COUNTS, ref)["joint"]
                r["joint"][f"{sv}_{name}_vs_{ref}"] = {"crps": j[name]["mean_crps"], "ref_crps": j[ref]["mean_crps"], "d": j["delta_crps"], "ci": j["delta_crps_ci95"],
                                                        "cov80": j[name]["coverage_80"], "ref_cov80": j[ref]["coverage_80"], "by_count": {}}
                for n in gates.COUNTS:
                    jn = gates.pool(sv, name, (n,), ref)["joint"]
                    r["joint"][f"{sv}_{name}_vs_{ref}"]["by_count"][n] = {"d": jn["delta_crps"], "ci": jn["delta_crps_ci95"], "cov80": jn[name]["coverage_80"]}
        for name in ARMS:
            for ref in ("ik_mapblk", "pfn23"):
                r["brier"][f"{name}_vs_{ref}"] = gates.table(name, ref)
        for sv, b in bench.items():
            for name in ARMS + ("ik_mapblk",):
                r["sides"][f"{sv}_{name}"] = sides(b, name if name != "ik_mapblk" else "mapblk")
        res[ws] = r
    gates.BENCH = rnd
    def crit(name):
        cells = {f"{ws}_{sv}": res[ws]["joint"][f"{sv}_{name}_vs_ik_mapblk"] for ws in ("random", "campaign") for sv in rnd}
        c = {k: {"cov80_ge_0.60": j["cov80"] >= 0.60, "not_sig_worse_than_ik": j["ci"][0] <= 0} for k, j in cells.items()}
        return c | {"works": all(all(x.values()) for x in c.values())}
    res["works_ccs39"] = crit("ccs39"); res["works_ik39"] = crit("ik39")
    pa = res["campaign"]["joint"]["parihaka_ik39_vs_ik38"]; f3 = res["campaign"]["joint"]["f3_ik39_vs_ik38"]
    res["primary"] = {"parihaka_campaign_sig_better_than_ik38": pa["ci"][1] < 0, "f3_campaign_not_sig_worse_than_ik38": f3["ci"][0] <= 0}
    res["primary"]["supported"] = all(res["primary"].values())
    WORK.mkdir(exist_ok=True); (WORK / "gate39.json").write_text(json.dumps(res, indent=1, default=float))
    for ws in ("random", "campaign"):
        for k, j in res[ws]["joint"].items():
            print(f"JOINT39 {ws:8s} {k:30s} CRPS {j['crps']:.2f} vs {j['ref_crps']:.2f} d {j['d']:+.2f} [{j['ci'][0]:+.2f}, {j['ci'][1]:+.2f}] cov80 {j['cov80']:.2f} vs {j['ref_cov80']:.2f} | "
                  + " ".join(f"n{n} {b['d']:+.2f}[{b['ci'][0]:+.2f},{b['ci'][1]:+.2f}] c{b['cov80']:.2f}" for n, b in j["by_count"].items()), flush=True)
        for k, t in res[ws]["brier"].items():
            for sv in t:
                print(f"BRIER39 {ws:8s} {sv:8s} {k:18s} " + " ".join(f"n{n} {c['brier']:.3f}/{c['ref_brier']:.3f} {c['delta']:+.3f}{'*' if c['sig_better'] or c['sig_worse'] else ''}" for n, c in t[sv].items()), flush=True)
        for k, sd in res[ws]["sides"].items():
            print(f"SIDES39 {ws:8s} {k:20s} below P10 {sd['below_p10']:.2f} above P90 {sd['above_p90']:.2f} (n {sd['n']})", flush=True)
    print("PRIMARY39", json.dumps(res["primary"]), flush=True)
    print("WORKS_CCS39", json.dumps(res["works_ccs39"]), flush=True)
    print("WORKS_IK39", json.dumps(res["works_ik39"]), flush=True)


if __name__ == "__main__":
    {"fit": fit, "all": all_runs, "gate": gate}[sys.argv[1]](*sys.argv[2:])
