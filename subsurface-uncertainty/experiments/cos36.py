#!/usr/bin/env python3
"""REGISTRY #36 (step E): B2' (run23/pfn.pt) as the secondary variable in collocated cosimulation (arm cckb36).

cckb36 is riv35's cck35 with one change: the secondary is Z = logit of B2''s P(success) (P clipped to [0.002, 0.998]),
instead of a CV-calibrated seismic trend. Everything else is cck35's: Markov-1 collocated simple cokriging of
standardized thickness, rho clipped to [0, 0.95], range by block CV over riv35.RANGES, conditioning by cokriging of an
unconditional Gaussian pair (randomized spectral method), 16 realizations, thickness clipped at 0, depth from
riv35.depth_model, scoring with realizations.

B2' inputs (registration #36):
  map  B2' conditioned on all of the run's wells, queried on a lattice (every STRIDE-th trace, offset OFFSET) inside
       the fold's test blocks; the logit is interpolated bilinearly to every test-block trace, the weights renormalized
       over the lattice points that lie in the test blocks (block edges); standardized over the fold's test blocks;
       Z = 0 outside them (not scored).
  oof  for each leave-one-block-out CV fold of the run's wells (baseline_ik.block_folds, as #35), B2' conditioned on
       that fold's training wells only, queried at its held-out wells; standardized with the map's mean and sd.
       rho = corr(well thickness, oof); the range is chosen with oof at the held-out wells.

Commands:
  python experiments/cos36.py inputs SURVEY WELLSET              local (labels, wells, #18 maps) -> /tmp/cos36/inputs_SURVEY_WELLSET.json
  python experiments/cos36.py b2 --ckpt run23/pfn.pt --inputs IN.json --out OUT.npz [--lines OUT.txt] [--device cuda]
                                                                 where the weights are (Kaggle): B2' forward passes
  python experiments/cos36.py decode LINES.txt IN.json OUT.npz   rebuild the .npz from printed checksummed lines
  python experiments/cos36.py fit  SURVEY WELLSET TAG FOLD       one run -> <bench>/scores/cckb36_<TAG>_f<FOLD>
  python experiments/cos36.py all  SURVEY WELLSET                every run (skips finished ones)
  python experiments/cos36.py gate [--repo] [--model M]          registered comparisons -> /tmp/cos36/gate36.json
  python experiments/cos36.py selftest                           synthetic checks (no data, no weights)
B2' outputs are read from /tmp/cos36/b2_SURVEY_WELLSET.npz; its inputs_md5 must match the local inputs file.
SURVEY = parihaka | f3; WELLSET = random (#20 wells) | campaign (#34 wells).
"""
import argparse, base64, hashlib, json, shutil, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))
COUNTS = (5, 15, 40, 300); TAGS = tuple(f"n{n}" for n in COUNTS)
STRIDE, OFFSET = 4, 2
P_CLIP = (0.002, 0.998)
NAME = "cckb36"
WORK = Path("/tmp/cos36")
K = 8                                              # B2' feature count (ssl_pc1..8)
LINE = 1000                                        # characters per printed line


# ---------------------------------------------------------------- B2' map handling
def logit(p):
    p = np.clip(np.asarray(p, np.float64), *P_CLIP)
    return np.log(p / (1 - p))


def lattice(test, stride=STRIDE, offset=OFFSET):
    """Lattice traces (il, xl) inside the test mask."""
    n_il, n_xl = test.shape
    li, lx = np.meshgrid(np.arange(offset, n_il, stride), np.arange(offset, n_xl, stride), indexing="ij")
    keep = test[li, lx]
    return li[keep], lx[keep]


def upsample(lat_il, lat_xl, vals, test, stride=STRIDE, offset=OFFSET):
    """Bilinear interpolation of lattice values to every trace of the test mask. Weights are renormalized over the
    surrounding lattice points that lie in the test mask; a trace with none of its four (rare) gets the nearest one."""
    n_il, n_xl = test.shape
    gi, gx = len(range(offset, n_il, stride)), len(range(offset, n_xl, stride))
    Gv = np.full((gi, gx), np.nan); Gv[(lat_il - offset) // stride, (lat_xl - offset) // stride] = vals
    ti, tx = np.nonzero(test)
    u = np.clip((ti - offset) / stride, 0, gi - 1); w = np.clip((tx - offset) / stride, 0, gx - 1)
    u0 = np.floor(u).astype(int); w0 = np.floor(w).astype(int)
    u1 = np.minimum(u0 + 1, gi - 1); w1 = np.minimum(w0 + 1, gx - 1); fu = u - u0; fw = w - w0
    num = np.zeros(ti.size); den = np.zeros(ti.size)
    for a, b, wt in ((u0, w0, (1 - fu) * (1 - fw)), (u1, w0, fu * (1 - fw)), (u0, w1, (1 - fu) * fw), (u1, w1, fu * fw)):
        g = Gv[a, b]; ok = np.isfinite(g) & (wt > 0)
        num[ok] += wt[ok] * g[ok]; den[ok] += wt[ok]
    out = np.full(test.shape, np.nan)
    good = den > 0; out[ti[good], tx[good]] = num[good] / den[good]
    if (~good).any():                                        # nearest lattice value
        for i, j in zip(ti[~good], tx[~good]):
            k = int(np.argmin((lat_il - i) ** 2 + (lat_xl - j) ** 2)); out[i, j] = vals[k]
    return out


def oof_mask(run):
    """Wells that get an out-of-fold B2' value: held out by a CV fold whose training set is not empty."""
    m = np.zeros(len(run["il"]), bool)
    for ho, tr in run["cv"]:
        if tr:
            m[ho] = True
    return m


# ---------------------------------------------------------------- inputs (local, needs the data)
def inputs(s, wellset):
    import riv35, eval21_inputs as e21
    from wells import fold_masks
    maps = np.stack([np.load(f"{riv35.ATTR[s][1]}/ssl_pc{k + 1}.npy") for k in range(K)]).astype(np.float64)
    maps = (maps - maps.mean((1, 2), keepdims=True)) / maps.std((1, 2), keepdims=True)          # as eval21_inputs.pack
    code = lambda v: "".join(e21.A[x] for x in np.clip(np.round((v + 4) * 8), 0, 63).astype(int).ravel())
    out = {"survey": s, "wellset": wellset, "stride": STRIDE, "offset": OFFSET, "folds": {}, "runs": {}}
    for tag in TAGS:
        for f in range(4):
            R = riv35.load_run(s, wellset, tag, f); n_il, n_xl = R["shape"][:2]
            out.update(M=max(n_il, n_xl), H=R["H"], shape=[n_il, n_xl])
            if str(f) not in out["folds"]:
                li, lx = lattice(fold_masks(R["split"], f, (n_il, n_xl))[0])
                out["folds"][str(f)] = {"il": li.tolist(), "xl": lx.tolist(), "feat": code(maps[:, li, lx].T)}
            il, xl = R["xy"][:, 0].astype(int), R["xy"][:, 1].astype(int)
            out["runs"][f"{tag}_f{f}"] = {"il": il.tolist(), "xl": xl.tolist(), "cnt": R["ind"].sum(1).astype(int).tolist(),
                                          "feat": code(maps[:, il, xl].T), "cv": [[ho.tolist(), tr.tolist()] for ho, tr in R["folds"]]}
            print("INPUTS36", s, wellset, tag, f, len(il), "wells,", len(out["folds"][str(f)]["il"]), "lattice traces", flush=True)
    WORK.mkdir(parents=True, exist_ok=True); p = WORK / f"inputs_{s}_{wellset}.json"
    txt = json.dumps(out, separators=(",", ":")); p.write_text(txt)
    print("INPUTS36", p, "md5", hashlib.md5(txt.encode()).hexdigest()[:12], flush=True)


def decode_feat(s):
    A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    return (np.array([A.index(ch) for ch in s], np.float32) / 8 - 4).reshape(-1, K)


# ---------------------------------------------------------------- B2' forward passes (where the weights are)
def b2(a):
    import torch, pfn23
    txt = Path(a.inputs).read_text(); inp = json.loads(txt); md5 = hashlib.md5(txt.encode()).hexdigest()
    model = pfn23.PFN23(); model.load_state_dict(torch.load(a.ckpt, map_location="cpu")["model"]); model.eval(); model.to(a.device)
    M, H = inp["M"], inp["H"]; t = lambda x: torch.tensor(np.asarray(x), dtype=torch.float32, device=a.device)[None]

    def run(w, net, wf, q, qf):
        ps = []
        with torch.no_grad():
            for s in range(0, len(q), a.chunk):
                ps.append(torch.sigmoid(model(t(w), t(net), t(wf), t(q[s:s + a.chunk]), t(qf[s:s + a.chunk])))[0].cpu().numpy())
        return np.concatenate(ps) if ps else np.zeros(0)
    out = {"inputs_md5": np.array(md5)}; blob = []; t0 = time.time()
    for key in sorted(inp["runs"]):
        r = inp["runs"][key]; fo = inp["folds"][key.split("_f")[1]]
        W = np.column_stack([r["il"], r["xl"]]) / M; net = np.array(r["cnt"]) / H; wf = decode_feat(r["feat"])
        Q = np.column_stack([fo["il"], fo["xl"]]) / M; qf = decode_feat(fo["feat"])
        p_lat = run(W, net, wf, Q, qf)
        oof = np.zeros(len(W))
        for ho, tr in r["cv"]:
            if tr:
                oof[ho] = run(W[tr], net[tr], wf[tr], W[ho], wf[ho])
        b_lat = np.round(255 * p_lat).astype(np.uint8); b_oof = np.round(255 * oof).astype(np.uint8)
        out[f"{key}_lat"] = b_lat; out[f"{key}_oof"] = b_oof; blob += [b_lat, b_oof[oof_mask(r)]]
        print(f"B2 {key}: {len(Q)} lattice, {int(oof_mask(r).sum())} oof, mean P {p_lat.mean():.3f} ({time.time() - t0:.0f} s)", flush=True)
    np.savez_compressed(a.out, **out); print("B2 wrote", a.out, flush=True)
    if a.lines:
        h = write_lines(np.concatenate(blob), a.lines)
        print("B2 lines", a.lines, "blob md5", h, "inputs md5", md5[:12], flush=True)


def write_lines(blob, path):
    """One byte per value, base64, in numbered checksummed lines "L<i> <md5[:8]> <chunk>" (as decode20.py)."""
    b = base64.b64encode(np.asarray(blob, np.uint8).tobytes()).decode()
    with open(path, "w") as fh:
        for i in range(0, len(b), LINE):
            c = b[i:i + LINE]; fh.write(f"L{i // LINE} {hashlib.md5(c.encode()).hexdigest()[:8]} {c}\n")
    return hashlib.md5(b.encode()).hexdigest()[:12]


def decode(lines_p, inp_p, out_p):
    txt = Path(inp_p).read_text(); inp = json.loads(txt); chunks = {}
    for l in open(lines_p):
        if not l.strip():
            continue
        tag, md5, c = l.split()
        assert hashlib.md5(c.encode()).hexdigest()[:8] == md5, f"{tag}: checksum mismatch"
        chunks[int(tag[1:])] = c
    assert sorted(chunks) == list(range(len(chunks))), "missing lines"
    blob = np.frombuffer(base64.b64decode("".join(chunks[i] for i in range(len(chunks)))), np.uint8)
    out = {"inputs_md5": np.array(hashlib.md5(txt.encode()).hexdigest())}; k = 0
    for key in sorted(inp["runs"]):
        r = inp["runs"][key]; n = len(inp["folds"][key.split("_f")[1]]["il"]); m = oof_mask(r)
        out[f"{key}_lat"] = blob[k:k + n].copy(); k += n
        o = np.zeros(len(r["il"]), np.uint8); o[m] = blob[k:k + int(m.sum())]; k += int(m.sum()); out[f"{key}_oof"] = o
    assert k == len(blob), (k, len(blob))
    np.savez_compressed(out_p, **out); print("decoded", len(inp["runs"]), "runs,", k, "values")


# ---------------------------------------------------------------- the arm
def secondary(inp, B, key, test):
    """Standardized secondary on the grid (0 outside the test blocks) and at the wells (NaN where no oof value)."""
    r = inp["runs"][key]; fo = inp["folds"][key.split("_f")[1]]
    Zt = upsample(np.array(fo["il"]), np.array(fo["xl"]), logit(B[f"{key}_lat"] / 255.0), test)
    ms = float(np.nanmean(Zt[test])); ss = float(np.nanstd(Zt[test])) or 1.0
    Zg = np.zeros(test.shape); Zg[test] = (Zt[test] - ms) / ss
    Zw = np.full(len(r["il"]), np.nan); m = oof_mask(r); Zw[m] = (logit(B[f"{key}_oof"][m] / 255.0) - ms) / ss
    return Zg, Zw, {"z_mean": ms, "z_sd": ss, "n_oof": int(m.sum())}


def cosim(xy, v, folds, Zw, Zg, H, rng, n_real=None):
    """cck35's cokriging and cosimulation with a given secondary (Zg on the grid, Zw at the wells, both standardized)."""
    from riv35 import RANGES, NUGGET, N_REAL, sk_solve, sk_weights, cck_coef, gaussian_field
    from scipy.special import ndtr
    n_real = n_real or N_REAL; n_il, n_xl = Zg.shape
    ok = np.isfinite(Zw)
    rho = float(np.corrcoef(v[ok], Zw[ok])[0, 1]) if ok.sum() >= 4 and v[ok].std() > 0 and Zw[ok].std() > 0 else 0.0
    rho = float(np.clip(np.nan_to_num(rho), 0.0, 0.95))
    mt, st = float(v.mean()), float(v.std()) or 1.0
    Yw = (v - mt) / st
    errs = {r: [] for r in RANGES}; P = {}
    for ho, tr in folds:                                          # range by block CV (oof secondary at held-out wells)
        if len(tr) < 3:
            continue
        m2, sd2 = float(v[tr].mean()), float(v[tr].std()) or 1.0
        for r in RANGES:
            W, q = sk_weights(xy[tr], xy[ho], r, NUGGET); c, mu, var = cck_coef(q, rho)
            y = c * (W @ ((v[tr] - m2) / sd2)) + mu * np.nan_to_num(Zw[ho])
            errs[r].extend(((m2 + sd2 * y - v[ho]) ** 2).tolist())
    if not any(errs.values()):
        return None
    r = min((k for k in errs if errs[k]), key=lambda k: np.mean(errs[k]))
    for ho, tr in folds:                                          # CV P(t >= H) at the chosen range
        if len(tr) < 3:
            continue
        m2, sd2 = float(v[tr].mean()), float(v[tr].std()) or 1.0
        W, q = sk_weights(xy[tr], xy[ho], r, NUGGET); c, mu, var = cck_coef(q, rho)
        y = c * (W @ ((v[tr] - m2) / sd2)) + mu * np.nan_to_num(Zw[ho])
        mean, sd = m2 + sd2 * y, sd2 * np.sqrt(var) + 1e-6
        for j, k in enumerate(ho):
            P[int(k)] = float(1 - ndtr((H - 0.5 - mean[j]) / sd[j]))
    ii, xx = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij"); tg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float)
    Kinv = sk_solve(xy, r, NUGGET); W, q = sk_weights(xy, tg, r, NUGGET, Kinv); c, mu, var = cck_coef(q, rho)
    Z = Zg.ravel()
    Ystar = c * (W @ Yw) + mu * Z
    il, xl = xy[:, 0].astype(int), xy[:, 1].astype(int); fields = []
    for _ in range(n_real):                                       # conditioning by cokriging
        Yu = gaussian_field(rng, (n_il, n_xl), r, NUGGET)
        Zu = rho * Yu + np.sqrt(1 - rho ** 2) * rng.standard_normal((n_il, n_xl)).astype(np.float32)
        Yuk = c * (W @ Yu[il, xl]) + mu * Zu.ravel()
        fields.append((mt + st * (Ystar + Yu.ravel() - Yuk)).reshape(n_il, n_xl))
    return fields, {"rho": rho, "range": r, "cv_mse": float(np.mean(errs[r])), "cv_p": P,
                    "mean_sd_check": [float(np.mean(var)), float(np.std(Ystar))], "mean_thickness": mt, "sd_thickness": st}


def load_b2(s, wellset):
    ip = WORK / f"inputs_{s}_{wellset}.json"; txt = ip.read_text()
    B = np.load(WORK / f"b2_{s}_{wellset}.npz")
    if str(B["inputs_md5"]) != hashlib.md5(txt.encode()).hexdigest():
        raise SystemExit(f"{ip}: B2' outputs were made from different inputs (md5 mismatch)")
    return json.loads(txt), B


def fit(s, wellset, tag, fold, inp=None, B=None):
    import riv35
    from wells import fold_masks
    fold = int(fold); R = riv35.load_run(s, wellset, tag, fold); key = f"{tag}_f{fold}"
    if inp is None:
        inp, B = load_b2(s, wellset)
    r = inp["runs"][key]
    assert r["il"] == R["xy"][:, 0].astype(int).tolist() and r["xl"] == R["xy"][:, 1].astype(int).tolist(), "wells differ from inputs"
    assert [[ho.tolist(), tr.tolist()] for ho, tr in R["folds"]] == r["cv"], "CV folds differ from inputs"
    test = fold_masks(R["split"], fold, R["shape"][:2])[0]
    Zg, Zw, zinfo = secondary(inp, B, key, test)
    bench = Path(R["d"]["bench"]); out_scores = bench / "scores" / f"{NAME}_{tag}_f{fold}"
    cvdir = WORK / "cv" / wellset / s; cvdir.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng([36, fold, COUNTS[TAGS.index(tag)], 0 if s == "parihaka" else 1, 0 if wellset == "random" else 1])
    t0 = time.time(); v = R["ind"].sum(1).astype(float)
    res = cosim(R["xy"], v, R["folds"], Zw, Zg, R["H"], rng)
    if res is None:
        info = {"skipped": "too few wells"}; sc = None
    else:
        fields, info = res
        zc, dinfo = riv35.depth_model(R); info["depth"] = dinfo
        rd = WORK / "real" / f"{s}_{wellset}_{tag}_f{fold}"; rd.mkdir(parents=True, exist_ok=True)
        riv35.realize(R, rd, fields, zc); sc = riv35.score(R, NAME, fold, tag, out_scores, realizations=rd)
        shutil.rmtree(rd, ignore_errors=True)
    yw = (v >= R["H"]).astype(int); cp = info.pop("cv_p", {})
    info |= zinfo | {"cv_brier_success": float(np.mean([(cp[j] - yw[j]) ** 2 for j in cp])) if cp else None, "cv_n": len(cp),
                     "runtime_s": round(time.time() - t0, 1),
                     "simulation": "cck35 (Markov-1 collocated simple cokriging, conditioning by cokriging) with secondary = logit P_B2'"}
    (cvdir / f"{NAME}_{tag}_f{fold}.json").write_text(json.dumps(info, indent=1))
    msg = f"Brier {sc['brier']:.3f} AUC {sc['auc']:.3f} CRPS {sc.get('joint', {}).get('mean_crps', float('nan')):.2f}" if sc else "skipped"
    print(f"COS36 {s} {wellset} {tag} f{fold}: {msg} rho {info.get('rho', '')} range {info.get('range', '')} {info['runtime_s']}s", flush=True)


def all_runs(s, wellset):
    import riv35
    inp, B = load_b2(s, wellset); bench = Path(riv35.D(s, wellset)["bench"])
    for tag in TAGS:
        for f in range(4):
            if (WORK / "cv" / wellset / s / f"{NAME}_{tag}_f{f}.json").exists() and (bench / "scores" / f"{NAME}_{tag}_f{f}" / "scores.json").exists():
                continue
            fit(s, wellset, tag, f, inp, B)


# ---------------------------------------------------------------- the registered comparisons
def gate(repo=False, model=NAME):
    import gates
    if repo:          # the score folders committed in the repo (for reruns of the gate without the data)
        rnd = {"parihaka": str(ROOT / "runs/ik_parihaka"), "f3": str(ROOT / "runs/f3/bench")}
        camp = {k: str(ROOT / f"runs/camp34/{k}") for k in rnd}
    else:
        rnd = dict(gates.BENCH); camp = {k: f"/tmp/camp34/{k}" for k in rnd}
    refs = [m for m in ("cck35", "rk35", "ik_mapblk") if m != model]
    def jd(j):
        jj = j["joint"]; ref = [k for k in jj if k not in (model, "delta_crps", "delta_crps_ci95")][0]
        lo, hi = jj["delta_crps_ci95"]
        return {"crps": jj[model]["mean_crps"], "ref_crps": jj[ref]["mean_crps"], "delta": jj["delta_crps"], "ci": [lo, hi],
                "sig_better": hi < 0, "sig_worse": lo > 0, "cov80": jj[model]["coverage_80"], "ref_cov80": jj[ref]["coverage_80"]}
    res = {}
    for ws, bench in (("random", rnd), ("campaign", camp)):
        gates.BENCH = bench; res[ws] = {}
        for sv in bench:
            cell = {"pooled": {ref: jd(gates.pool(sv, model, COUNTS, ref)) for ref in refs}, "by_count": {}, "brier": {}}
            for n in COUNTS:
                bc = {ref: jd(gates.pool(sv, model, (n,), ref)) for ref in refs}
                hb = min(bc, key=lambda m: bc[m]["ref_crps"]); bc["best_in_hindsight"] = bc[hb] | {"rival": hb}
                cell["by_count"][n] = bc
                cell["brier"][n] = {ref: gates.paired(sv, model, n, ref) for ref in ("pfn23", "best35")}
            cell["claim"] = {"better_than_rivals": all(cell["pooled"][m]["sig_better"] for m in ("cck35", "rk35") if m in refs),
                             "better_than_kriging": all(cell["pooled"][m]["sig_better"] for m in refs),
                             "worse_than": [m for m in refs if cell["pooled"][m]["sig_worse"]]}
            rho = {}
            for arm, cvroot in ((model, WORK / "cv" / ws / sv), ("cck35", ROOT / "runs/riv35/cv" / ws / sv)):
                vals = {n: [json.loads(p.read_text()).get("rho") for f in range(4) if (p := cvroot / f"{arm}_n{n}_f{f}.json").exists()] for n in COUNTS}
                rho[arm] = {n: v for n, v in vals.items() if v and all(x is not None for x in v)}
            cell["rho"] = rho; res[ws][sv] = cell
    gates.BENCH = rnd
    pr = lambda ws, sv, ref: res[ws][sv]["pooled"].get(ref, {})
    res["predictions"] = {
        "P1_f3_better_than_cck35_pooled": {ws: bool(pr(ws, "f3", "cck35").get("sig_better")) for ws in res if ws in ("random", "campaign")},
        "P2_f3_random_better_than_ik_pooled": bool(pr("random", "f3", "ik_mapblk").get("sig_better")),
        "P3_parihaka_no_sig_diff_vs_ik_pooled": {ws: not (pr(ws, "parihaka", "ik_mapblk").get("sig_better") or pr(ws, "parihaka", "ik_mapblk").get("sig_worse"))
                                                 for ws in ("random", "campaign")},
        "P4_brier_not_sig_better_than_b2_cells": sum(not res[ws][sv]["brier"][n]["pfn23"]["sig_better"]
                                                     for ws in ("random", "campaign") for sv in rnd for n in COUNTS)}
    WORK.mkdir(parents=True, exist_ok=True); outp = WORK / ("gate36.json" if model == NAME else f"gate36_{model}.json")
    outp.write_text(json.dumps(res, indent=1, default=float))
    for ws in ("random", "campaign"):
        for sv in rnd:
            c = res[ws][sv]
            print(f"GATE36 {ws:8s} {sv:8s} pooled CRPS {model} {list(c['pooled'].values())[0]['crps']:.2f} | "
                  + " | ".join(f"vs {m} {d['ref_crps']:.2f} d {d['delta']:+.2f} [{d['ci'][0]:+.2f}, {d['ci'][1]:+.2f}]" for m, d in c["pooled"].items())
                  + f" | claim {c['claim']}", flush=True)
            for n in COUNTS:
                b = c["by_count"][n]; h = b["best_in_hindsight"]; br = c["brier"][n]["pfn23"]
                print(f"GATE36 {ws:8s} {sv:8s} n{n:<3d} " + " ".join(f"{m} d {b[m]['delta']:+.2f} [{b[m]['ci'][0]:+.2f}, {b[m]['ci'][1]:+.2f}]" for m in refs)
                      + f" | hindsight {h['rival']} | cov80 {b[refs[0]]['cov80']:.2f} | Brier vs B2' {br['delta']:+.3f} [{br['ci'][0]:+.3f}, {br['ci'][1]:+.3f}]", flush=True)
    print("PRED36", json.dumps(res["predictions"]), flush=True)


# ---------------------------------------------------------------- self-test (no data, no weights)
def selftest():
    import riv35
    rng = np.random.default_rng(36)
    # (1) upsampling: bilinear reproduces a linear field away from block edges; every test trace gets a value
    test = np.zeros((120, 90), bool); test[10:60, 5:45] = True; test[70:115, 50:88] = True
    li, lx = lattice(test); f = lambda i, j: 0.3 * i - 0.7 * j + 2.0
    up = upsample(li, lx, f(li, lx), test)
    core = np.zeros_like(test); core[14:57, 8:42] = True; core[74:112, 54:85] = True
    ii, xx = np.nonzero(core); err = float(np.abs(up[ii, xx] - f(ii, xx)).max())
    print("SELFTEST upsample: max error on block interiors", err, "| test traces without a value", int(np.isnan(up[test]).sum()))
    assert err < 1e-9 and not np.isnan(up[test]).any()
    # (2) the oof mask, and the printed-lines encoding round trip
    run = {"il": [0, 1, 2, 3], "cv": [[[0, 1], [2, 3]], [[2], []], [[3], [0, 1]]]}
    assert oof_mask(run).tolist() == [True, True, False, True]
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        inp = {"folds": {"0": {"il": list(range(2500))}}, "runs": {"n5_f0": run}}
        Path(td, "in.json").write_text(json.dumps(inp)); lat = rng.integers(0, 256, 2500).astype(np.uint8); oof = np.array([7, 255, 0, 9], np.uint8)
        write_lines(np.concatenate([lat, oof[oof_mask(run)]]), Path(td, "l.txt")); decode(Path(td, "l.txt"), Path(td, "in.json"), Path(td, "o.npz"))
        D = np.load(Path(td, "o.npz")); assert (D["n5_f0_lat"] == lat).all() and D["n5_f0_oof"].tolist() == [7, 255, 0, 9]
    print("SELFTEST lines: encode/decode round trip OK")
    # (3) cosimulation with an informative secondary vs an uninformative one (synthetic): rho recovered from oof
    #     values, realizations reproduce the cokriging mean, and block-sum CRPS improves with the informative one
    shp = (96, 96); nw = 30; H = 1.0; crps_inf, crps_non, rhos = [], [], []
    ii, xx = np.meshgrid(np.arange(shp[0]), np.arange(shp[1]), indexing="ij"); allxy = np.column_stack([ii.ravel(), xx.ravel()])
    blocks = [(slice(a, a + 32), slice(b, b + 32)) for a in (0, 32, 64) for b in (0, 32, 64)]
    def crps(X, x):
        X = np.asarray(X); return float(np.abs(X - x).mean() - 0.5 * np.abs(X[:, None] - X[None]).mean())
    for rep in range(4):
        Y = riv35.gaussian_field(rng, shp, 30.0, riv35.NUGGET).astype(np.float64)
        Zi = 0.8 * Y + 0.6 * rng.standard_normal(shp); Zn = rng.standard_normal(shp)
        T = 10.0 + 3.0 * Y
        wi = rng.choice(allxy.shape[0], nw, replace=False); xy = allxy[wi].astype(float); v = T[xy[:, 0].astype(int), xy[:, 1].astype(int)]
        bid = (xy[:, 0] // 32 * 3 + xy[:, 1] // 32).astype(int)
        folds = [(np.flatnonzero(bid == b), np.flatnonzero(bid != b)) for b in np.unique(bid)]
        for informative, Zs, store in ((True, Zi, crps_inf), (False, Zn, crps_non)):
            Zs = (Zs - Zs.mean()) / Zs.std(); Zw = Zs[xy[:, 0].astype(int), xy[:, 1].astype(int)]
            fields, info = cosim(xy, v, folds, Zw, Zs, H, np.random.default_rng(rep), n_real=48)
            F = np.stack(fields)
            store.append(float(np.mean([crps(F[:, a, b].sum((1, 2)), T[a, b].sum()) for a, b in blocks])))
            if informative:
                rhos.append(info["rho"])
                if rep == 0:
                    print("SELFTEST cosim: corr(mean of realizations, truth)", round(float(np.corrcoef(F.mean(0).ravel(), T.ravel())[0, 1]), 3))
    print("SELFTEST rho (true 0.8):", [round(r, 2) for r in rhos])
    print("SELFTEST block-sum CRPS informative vs noise secondary:", [round(a, 1) for a in crps_inf], [round(b, 1) for b in crps_non])
    assert min(rhos) > 0.6 and np.mean(crps_inf) < np.mean(crps_non)
    # (4) riv35's own checks of the cokriging weights and the cosimulation variance (the code cckb36 reuses)
    riv35.selftest()
    print("SELFTEST36 PASS")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "b2":
        ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--ckpt", required=True); ap.add_argument("--inputs", required=True)
        ap.add_argument("--out", required=True); ap.add_argument("--lines"); ap.add_argument("--device", default="cpu"); ap.add_argument("--chunk", type=int, default=4096)
        b2(ap.parse_args())
    elif cmd == "gate":
        ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--repo", action="store_true"); ap.add_argument("--model", default=NAME)
        a = ap.parse_args(); gate(a.repo, a.model)
    else:
        {"inputs": inputs, "decode": decode, "fit": fit, "all": all_runs, "selftest": selftest}[cmd](*sys.argv[2:])
