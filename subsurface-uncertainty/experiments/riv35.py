#!/usr/bin/env python3
"""REGISTRY #35 (step D): seismic-aware rivals to B2', every choice made on the fold's training wells only.

Arms (registration #35):
  rk35   kriging with a seismic trend (regression kriging): drift chosen by leave-one-block-out CV among none, each of
         the 12 maps, each pair, and ridge regressions on all 12; range by the same CV. Depth the same way.
  cck35  collocated cokriging / cosimulation (Markov model 1): primary = thickness, secondary = the best non-empty
         CV-chosen trend map (refitted inside the CV folds), rho from the out-of-fold secondary at the wells; simple
         cokriging (well means); realizations by conditioning an unconditional Gaussian pair (Y, rho Y + sqrt(1-rho^2) e)
         with the same weights (conditioning by cokriging). Depth as rk35.
  gb35   attribute ML: P(thickness >= H) from the 12 maps + coordinates, L2 logistic regression or gradient boosting,
         chosen with its regularization by block-CV Brier. P used directly (no realizations).
  best35 per fold, the arm above with the lowest block-CV Brier of well success on the training wells.

Commands:
  python experiments/riv35.py fit  SURVEY WELLSET TAG FOLD ARM   one run -> scores/<ARM>_<TAG>_f<FOLD> (+ cv json)
  python experiments/riv35.py all  SURVEY WELLSET [ARMS...]      every run (skips finished ones), then best35
  python experiments/riv35.py gate                               the registered comparisons -> /tmp/riv35/gate35.json
  python experiments/riv35.py selftest                           synthetic checks of the cokriging and the cosimulation
SURVEY = parihaka | f3; WELLSET = random (#20 wells) | campaign (#34 wells).
"""
import json, shutil, subprocess, sys, time, tomllib
from pathlib import Path
import numpy as np
from scipy.special import ndtr

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))
PY = sys.executable
COUNTS = (5, 15, 40, 300); TAGS = tuple(f"n{n}" for n in COUNTS)
RANGES = [25, 50, 100, 200, 400, 800, 1600, 3200, 6400]; NUGGET = 0.05; N_REAL = 16
LAMBDAS = [0.3, 3.0, 30.0]                     # ridge strengths (on standardized maps), chosen inside the CV
HAND_T = ["bright_samples", "rms"]; HAND_Z = ["bright_center_t", "envelope_peak_t"]
SSL = [f"ssl_pc{i}" for i in range(1, 9)]; MAPS = SSL + HAND_T + HAND_Z
ATTR = {"parihaka": ("/tmp/apf_h20/attributes", "/tmp/apf_h20/attributes_ssl"), "f3": ("/tmp/f3/attributes", "/tmp/f3/attributes_ssl")}
WORK = Path("/tmp/riv35")


def D(s, wellset):
    import eval20_inputs
    d = dict(eval20_inputs.LOCAL[s])
    if wellset == "campaign":
        d["bench"] = f"/tmp/camp34/{s}"
    d["lin"] = str(Path(d["split"]).parent / "lineament_map.npy")
    return d


# ---------------------------------------------------------------- kriging pieces
def cov(h, a, nugget):
    return (1 - nugget) * np.exp(-3.0 * h / a) + nugget * (h == 0)


def sk_solve(xy_w, a, nugget):
    Dm = np.sqrt(((xy_w[:, None, :] - xy_w[None, :, :]) ** 2).sum(-1))
    return np.linalg.inv(cov(Dm, a, nugget))


def sk_weights(xy_w, xy_t, a, nugget, Kinv=None):
    """Simple-kriging weights (n_targets x n_wells) and q = k' K^-1 k, unit-sill exponential covariance."""
    Kinv = sk_solve(xy_w, a, nugget) if Kinv is None else Kinv
    n = len(xy_w); chunk = max(2000, int(4e7 // max(n * 2, 1)))
    W = np.empty((len(xy_t), n), np.float32); q = np.empty(len(xy_t), np.float64)
    for s in range(0, len(xy_t), chunk):
        t = xy_t[s:s + chunk]
        k = (1 - nugget) * np.exp(-3.0 * np.sqrt(((t[:, None, :] - xy_w[None, :, :]) ** 2).sum(-1)) / a)   # target off the wells: no nugget term
        w = k @ Kinv; W[s:s + chunk] = w; q[s:s + chunk] = np.einsum("ij,ij->i", w, k)
    return W, q


def cck_coef(q, rho):
    """Markov-1 collocated simple cokriging (standardized): lambda = c * w_sk, mu = rho (1 - c q), var = (1-rho^2)(1 - c q)."""
    c = (1 - rho ** 2) / np.clip(1 - rho ** 2 * q, 1e-9, None)
    return c, rho * (1 - c * q), np.clip((1 - rho ** 2) * (1 - c * q), 0, None)


def drift_fit(X, v, lam=0.0):
    n, p = X.shape
    A = np.column_stack([np.ones(n), X])
    if lam == 0.0:
        return np.linalg.lstsq(A, v, rcond=None)[0]
    R = lam * np.eye(p + 1); R[0, 0] = 0.0                       # intercept not penalized
    return np.linalg.solve(A.T @ A + R, A.T @ v)


def drift_eval(beta, X):
    return beta[0] + X @ beta[1:]


def drifts(n_wells):
    """Candidate drifts: (name, columns, ridge lambda). Unpenalized fits need n >= p + 3 (as baseline_ik)."""
    out = [("none", [], 0.0)]
    out += [(m, [m], 0.0) for m in MAPS if n_wells >= 4]
    out += [(f"{m1}+{m2}", [m1, m2], 0.0) for i, m1 in enumerate(MAPS) for m2 in MAPS[i + 1:] if n_wells >= 5]
    out += [(f"ridge@{l:g}", MAPS, l) for l in LAMBDAS if n_wells >= 3]
    return out


def ok_weights(xy_w, xy_t, a, nugget):
    import baseline_ik
    return baseline_ik.ok_weights(xy_w, xy_t, a, nugget)


def cv_rk(xy, v, F, folds, cands):
    """Block-CV squared error of regression kriging for every (drift, range); also the out-of-fold drift prediction.
    Kriging weights depend only on the well positions and the range, so they are solved once per (fold, range)."""
    table, oof = {}, {}
    Wc = {}
    def wk(i, r):
        if (i, r) not in Wc:
            ho, tr = folds[i]; Wc[(i, r)] = ok_weights(xy[tr], xy[ho], r, NUGGET)
        return Wc[(i, r)]
    for name, cols, lam in cands:
        X = F[:, [MAPS.index(c) for c in cols]] if cols else np.empty((len(v), 0))
        o = np.full(len(v), np.nan)
        errs = {r: [] for r in RANGES}
        for i, (ho, tr) in enumerate(folds):
            if len(tr) < (X.shape[1] + 2 if lam == 0 else 3):
                continue
            beta = drift_fit(X[tr], v[tr], lam); res = v[tr] - drift_eval(beta, X[tr]); o[ho] = drift_eval(beta, X[ho])
            for r in RANGES:
                pred = o[ho] + wk(i, r) @ res
                errs[r].extend(((pred - v[ho]) ** 2).tolist())
        for r in RANGES:
            if errs[r]:
                table[(name, r)] = float(np.mean(errs[r]))
        oof[name] = o
    return table, oof


def fold_brier_rk(xy, v, F, folds, cand, r, H):
    """Block-CV P(t >= H) of regression kriging with one (drift, range): Gaussian with the kriged mean and sd."""
    name, cols, lam = cand; X = F[:, [MAPS.index(c) for c in cols]] if cols else np.empty((len(v), 0)); p = {}
    import baseline_ik
    for ho, tr in folds:
        if len(tr) < (X.shape[1] + 2 if lam == 0 else 3):
            continue
        beta = drift_fit(X[tr], v[tr], lam); res = v[tr] - drift_eval(beta, X[tr])
        m = drift_eval(beta, X[ho]) + ok_weights(xy[tr], xy[ho], r, NUGGET) @ res
        sd = np.sqrt(baseline_ik.ok_variance(xy[tr], xy[ho], r, NUGGET, float(res.var()) or 1.0)) + 1e-6
        for j, k in enumerate(ho):
            p[int(k)] = float(1 - ndtr((H - 0.5 - m[j]) / sd[j]))
    return p


# ---------------------------------------------------------------- unconditional Gaussian field (exponential cov)
def gaussian_field(rng, shape, a, nugget, n_waves=1000):
    """Stationary unit-variance Gaussian field with cov (1-n) exp(-3h/a) + n [h=0], by the randomized spectral method
    (sum of cosines; for the 2D exponential covariance the spectral measure is the bivariate Cauchy, so wave vectors are
    z / (l sqrt(chi2_1)), l = a/3). Exact covariance at any range, unlike FFT embedding on a padded grid."""
    n0, n1 = shape; l = a / 3.0
    k = rng.standard_normal((n_waves, 2)) / (l * np.abs(rng.standard_normal((n_waves, 1))) + 1e-300)
    ph = rng.uniform(0, 2 * np.pi, n_waves)
    i = np.arange(n0, dtype=np.float64); j = np.arange(n1, dtype=np.float64); g = np.zeros(shape, np.float64)
    for s in range(0, n_waves, 50):          # cos(k0 i + k1 j + ph) = Re(e^{i k0 i} e^{i (k1 j + ph)}), outer products
        A = np.exp(1j * np.outer(i, k[s:s + 50, 0])); B = np.exp(1j * (np.outer(j, k[s:s + 50, 1]) + ph[s:s + 50]))
        g += (A @ B.T).real
    g *= np.sqrt(2.0 / n_waves)
    return (np.sqrt(1 - nugget) * g + np.sqrt(nugget) * rng.standard_normal(shape)).astype(np.float32)


# ---------------------------------------------------------------- data
def load_run(s, wellset, tag, fold):
    from parihaka_audit import load_array, to_il_xl_z
    from scoring import reservoir_lut
    import baseline_ik
    d = D(s, wellset); cfg = tomllib.loads(Path(d["config"]).read_text()); dec = cfg["decision"]
    lab = to_il_xl_z(load_array(d["labels"]), cfg["parihaka"]["axis_order"], []); n_il, n_xl, n_z = lab.shape
    z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z)
    lut = reservoir_lut(cfg, lab); del lab
    W = np.load(f"{d['bench']}/wells_{tag}_f{fold}.npz")
    xy = np.column_stack([W["il"], W["xl"]]).astype(float)
    ind = lut[W["facies"][:, z0:z1].astype(np.int64)].astype(np.float32)
    split = json.loads(Path(d["split"]).read_text())
    folds = baseline_ik.block_folds(xy, split, (n_il, n_xl))
    hand, ssl = ATTR[s]
    maps = baseline_ik.load_attributes(hand, HAND_T + HAND_Z) | baseline_ik.load_attributes(ssl, SSL)
    G = np.stack([maps[m] for m in MAPS], -1).astype(np.float32)          # (il, xl, 12), standardized over the map
    il, xl = W["il"].astype(int), W["xl"].astype(int)
    return dict(d=d, cfg=cfg, dec=dec, shape=(n_il, n_xl, z1 - z0), z=(z0, z1), H=dec["net_thickness_samples"], xy=xy,
                ind=ind, folds=folds, G=G, F=G[il, xl].astype(np.float64), split=split)


# ---------------------------------------------------------------- arms
def depth_model(R):
    """Reservoir-interval centre: regression kriging with the CV-chosen drift (as rk35), from wells with reservoir."""
    xy, ind, F, G = R["xy"], R["ind"], R["F"], R["G"]
    t = ind.sum(1); has = t > 0; n_il, n_xl, nz = R["shape"]
    zc_w = np.array([np.nonzero(r)[0].mean() if r.any() else np.nan for r in ind])
    if has.sum() < 3:
        return np.full((n_il, n_xl), np.nanmean(zc_w) if has.any() else nz / 2.0), {"drift": None}
    import baseline_ik
    fh = baseline_ik.block_folds(xy[has], R["split"], (n_il, n_xl))
    cands = drifts(int(has.sum())); table, _ = cv_rk(xy[has], zc_w[has], F[has], fh, cands)
    if not table:
        return np.full((n_il, n_xl), float(np.nanmean(zc_w))), {"drift": None}
    (name, r) = min(table, key=table.get); cand = [c for c in cands if c[0] == name][0]
    return rk_map(xy[has], zc_w[has], F[has], G, cand, r)[0], {"drift": name, "range": r}


def rk_map(xy, v, F, G, cand, r, sd=False):
    name, cols, lam = cand; ix = [MAPS.index(c) for c in cols]
    beta = drift_fit(F[:, ix] if cols else np.empty((len(v), 0)), v, lam); res = v - drift_eval(beta, F[:, ix] if cols else np.empty((len(v), 0)))
    n_il, n_xl = G.shape[:2]
    ii, xx = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij"); tg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float)
    Gf = G.reshape(-1, G.shape[-1])[:, ix] if cols else np.empty((tg.shape[0], 0))
    m = (drift_eval(beta, Gf) + ok_weights(xy, tg, r, NUGGET) @ res).reshape(n_il, n_xl)
    if not sd:
        return m, beta, res
    import baseline_ik
    s = np.sqrt(baseline_ik.ok_variance(xy, tg, r, NUGGET, float(res.var()) or 1.0)).reshape(n_il, n_xl)
    return m, s, beta, res


def realize(R, out, t_fields, zc):
    """Write realizations: one contiguous interval of thickness t centred on zc per column (as baseline_ik map mode)."""
    nz = R["shape"][2]; z = np.arange(nz, dtype=np.float32)[None, None, :]; mean_res = np.zeros(R["shape"], np.float32)
    for k, t in enumerate(t_fields):
        t = np.clip(t, 0, nz)
        real = (z >= (zc - t / 2)[..., None]) & (z < (zc + t / 2)[..., None])
        np.save(out / f"real_{k:03d}.npy", real.astype(np.uint8)); mean_res += real
    np.save(out / "prob.npy", (mean_res / len(t_fields)).astype(np.float16))


def arm_rk(R, out, rng):
    xy, F, G, H = R["xy"], R["F"], R["G"], R["H"]; v = R["ind"].sum(1).astype(float)
    cands = drifts(len(v)); table, _ = cv_rk(xy, v, F, R["folds"], cands)
    (name, r) = min(table, key=table.get); cand = [c for c in cands if c[0] == name][0]
    m, s, beta, res = rk_map(xy, v, F, G, cand, r, sd=True)
    zc, zinfo = depth_model(R)
    import baseline_ik
    fields = [m + s * baseline_ik.correlated_gaussian(rng, m.shape, r / 4.0) for _ in range(N_REAL)]   # as ik_mapblk
    realize(R, out, fields, zc)
    p = fold_brier_rk(xy, v, F, R["folds"], cand, r, H)
    return {"thickness_drift": name, "range": r, "cv_mse": table[(name, r)], "depth": zinfo, "cv_p": p,
            "simulation": "kriged mean + kriging sd x correlated Gaussian field (as ik_mapblk)"}


def arm_cck(R, out, rng):
    xy, F, G, H = R["xy"], R["F"], R["G"], R["H"]; v = R["ind"].sum(1).astype(float); n = len(v)
    cands = [c for c in drifts(n) if c[0] != "none"]
    table, oof = cv_rk(xy, v, F, R["folds"], cands)
    if not table:
        return None
    # secondary = the best non-empty trend by block-CV error; its map is refitted on all training wells
    sname = min(((k[0], e) for k, e in table.items()), key=lambda t: t[1])[0]; cand = [c for c in cands if c[0] == sname][0]
    ix = [MAPS.index(c) for c in cand[1]]
    beta = drift_fit(F[:, ix], v, cand[2]); n_il, n_xl = G.shape[:2]
    S = drift_eval(beta, G.reshape(-1, G.shape[-1])[:, ix].astype(np.float64)).reshape(n_il, n_xl)
    ms, ss = float(S.mean()), float(S.std()) or 1.0
    so = oof[sname]; ok = np.isfinite(so)
    rho = float(np.corrcoef(v[ok], so[ok])[0, 1]) if ok.sum() >= 4 and v[ok].std() > 0 and so[ok].std() > 0 else 0.0
    rho = float(np.clip(np.nan_to_num(rho), 0.0, 0.95))
    mt, st = float(v.mean()), float(v.std()) or 1.0
    Yw = (v - mt) / st
    # range by block CV of the collocated cokriging estimate (secondary refitted inside each fold)
    errs = {r: [] for r in RANGES}; P = {}
    for ho, tr in R["folds"]:
        if len(tr) < 3:
            continue
        b2 = drift_fit(F[tr][:, ix], v[tr], cand[2]); s_tr = drift_eval(b2, F[:, ix])
        Zh = (s_tr[ho] - ms) / ss; m2, sd2 = float(v[tr].mean()), float(v[tr].std()) or 1.0
        for r in RANGES:
            W, q = sk_weights(xy[tr], xy[ho], r, NUGGET); c, mu, var = cck_coef(q, rho)
            y = c * (W @ ((v[tr] - m2) / sd2)) + mu * Zh
            errs[r].extend(((m2 + sd2 * y - v[ho]) ** 2).tolist())
    r = min((k for k in errs if errs[k]), key=lambda k: np.mean(errs[k]))
    for ho, tr in R["folds"]:                                   # CV P(t >= H) at the chosen range
        if len(tr) < 3:
            continue
        b2 = drift_fit(F[tr][:, ix], v[tr], cand[2]); s_tr = drift_eval(b2, F[:, ix])
        m2, sd2 = float(v[tr].mean()), float(v[tr].std()) or 1.0
        W, q = sk_weights(xy[tr], xy[ho], r, NUGGET); c, mu, var = cck_coef(q, rho)
        y = c * (W @ ((v[tr] - m2) / sd2)) + mu * (s_tr[ho] - ms) / ss
        mean, sd = m2 + sd2 * y, sd2 * np.sqrt(var) + 1e-6
        for j, k in enumerate(ho):
            P[int(k)] = float(1 - ndtr((H - 0.5 - mean[j]) / sd[j]))
    # full grid
    ii, xx = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij"); tg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float)
    Kinv = sk_solve(xy, r, NUGGET); W, q = sk_weights(xy, tg, r, NUGGET, Kinv); c, mu, var = cck_coef(q, rho)
    Z = ((S - ms) / ss).ravel()
    Ystar = c * (W @ Yw) + mu * Z
    il, xl = xy[:, 0].astype(int), xy[:, 1].astype(int)
    zc, zinfo = depth_model(R); fields = []
    for _ in range(N_REAL):                                     # conditioning by cokriging
        Yu = gaussian_field(rng, (n_il, n_xl), r, NUGGET)
        Zu = rho * Yu + np.sqrt(1 - rho ** 2) * rng.standard_normal((n_il, n_xl)).astype(np.float32)
        Yuk = c * (W @ Yu[il, xl]) + mu * Zu.ravel()
        fields.append((mt + st * (Ystar + Yu.ravel() - Yuk)).reshape(n_il, n_xl))
    realize(R, out, fields, zc)
    return {"secondary": sname, "rho": rho, "range": r, "cv_mse": float(np.mean(errs[r])), "depth": zinfo, "cv_p": P,
            "simulation": "Markov-1 collocated simple cokriging; conditioning by cokriging of an unconditional Gaussian pair "
                          "(exponential covariance, randomized spectral method)",
            "mean_sd_check": [float(np.mean(var)), float(np.std(Ystar))]}


def arm_gb(R, rng):
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import HistGradientBoostingClassifier
    xy, F, H = R["xy"], R["F"], R["H"]; n_il, n_xl = R["G"].shape[:2]
    y = (R["ind"].sum(1) >= H).astype(int)
    X = np.column_stack([F, xy[:, 0] / n_il, xy[:, 1] / n_xl])
    models = {f"logit@{C:g}": (lambda C=C: LogisticRegression(C=C, max_iter=2000)) for C in (0.01, 0.1, 1.0, 10.0)}
    models["hgb"] = lambda: HistGradientBoostingClassifier(max_depth=3, learning_rate=0.1, max_iter=100,
                                                          min_samples_leaf=max(5, len(y) // 20), random_state=0)
    def fitp(mk, tr, te):
        if len(set(y[tr])) < 2:
            return np.full(len(te), y[tr].mean() if len(tr) else 0.25)
        m = mk().fit(X[tr], y[tr]); return m.predict_proba(X[te])[:, 1]
    cvb, cvp = {}, {}
    for k, mk in models.items():
        p = {}
        for ho, tr in R["folds"]:
            if len(tr) >= 2:
                for j, q in zip(ho, fitp(mk, tr, ho)):
                    p[int(j)] = float(q)
        if p:
            cvb[k] = float(np.mean([(p[j] - y[j]) ** 2 for j in p])); cvp[k] = p
    best = min(cvb, key=cvb.get)
    return best, models[best], X, y, fitp, {"model": best, "cv_brier_by_model": cvb, "cv_p": cvp[best]}


def cands_of(R, fold):
    from wells import fold_masks
    n_il, n_xl = R["G"].shape[:2]; sp = R["dec"]["candidate_spacing_traces"]
    lat = np.zeros((n_il, n_xl), bool); lat[sp // 2::sp, sp // 2::sp] = True
    test, _ = fold_masks(R["split"], fold, (n_il, n_xl)); return np.nonzero(lat & test)


def score(R, name, fold, tag, out_scores, realizations=None, cache=None):
    d = R["d"]
    cmd = [PY, str(ROOT / "scoring.py"), "--labels", d["labels"], "--config", d["config"], "--split", d["split"], "--fold", str(fold),
           "--wells", f"{d['bench']}/wells_{tag}_f{fold}.npz", "--lineament", d["lin"], "--window-only", "--name", name, "--out", str(out_scores)]
    if realizations:
        cmd += ["--realizations", str(realizations)]
    else:
        Path("/tmp/empty_real").mkdir(exist_ok=True); cmd += ["--realizations", "/tmp/empty_real", "--model-cache", str(cache)]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=str(ROOT))
    if r.returncode:
        print(r.stderr[-3000:]); raise SystemExit(f"scoring failed {name} {tag} f{fold}")
    sj = json.loads((Path(out_scores) / "scores.json").read_text()); sj["results"][name].pop("voxel", None)
    (Path(out_scores) / "scores.json").write_text(json.dumps(sj, indent=1))
    return sj["results"][name]


def fit(s, wellset, tag, fold, arm):
    fold = int(fold); R = load_run(s, wellset, tag, fold); bench = Path(R["d"]["bench"])
    out_scores = bench / "scores" / f"{arm}_{tag}_f{fold}"; cvdir = WORK / "cv" / wellset / s; cvdir.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng([35, fold, COUNTS[TAGS.index(tag)], 0 if s == "parihaka" else 1, 0 if wellset == "random" else 1])
    t0 = time.time()
    if arm in ("rk35", "cck35"):
        rd = WORK / "real" / f"{s}_{wellset}_{arm}_{tag}_f{fold}"; rd.mkdir(parents=True, exist_ok=True)
        info = (arm_rk if arm == "rk35" else arm_cck)(R, rd, rng)
        if info is None:
            info = {"skipped": "too few wells"}; res = None
        else:
            res = score(R, arm, fold, tag, out_scores, realizations=rd)
        shutil.rmtree(rd, ignore_errors=True)
    elif arm == "gb35":
        best, mk, X, y, fitp, info = arm_gb(R, rng)
        ci, cx = cands_of(R, fold); n_il, n_xl = R["G"].shape[:2]
        Xc = np.column_stack([R["G"][ci, cx].astype(np.float64), ci / n_il, cx / n_xl])
        if len(set(y)) < 2:
            p = np.full(len(ci), float(y.mean()))
        else:
            p = mk().fit(X, y).predict_proba(Xc)[:, 1]
        cache = WORK / f"cache_{s}_{wellset}_{tag}_{fold}.npz"
        np.savez(cache, ci=ci, cx=cx, p_model=p, mean_res=np.zeros(R["shape"], np.float16), method=f"gb35: {best}")
        res = score(R, arm, fold, tag, out_scores, cache=cache); cache.unlink()
    else:
        raise SystemExit(arm)
    yw = (R["ind"].sum(1) >= R["H"]).astype(int); cp = info.get("cv_p", {})
    info["cv_brier_success"] = float(np.mean([(cp[j] - yw[j]) ** 2 for j in cp])) if cp else None
    info["cv_n"] = len(cp); info["runtime_s"] = round(time.time() - t0, 1)
    info.pop("cv_p", None); (cvdir / f"{arm}_{tag}_f{fold}.json").write_text(json.dumps(info, indent=1))
    msg = f"Brier {res['brier']:.3f} AUC {res['auc']:.3f}" if res else "skipped"
    print(f"RIV35 {s} {wellset} {arm} {tag} f{fold}: {msg} cvB {info['cv_brier_success']} {info.get('thickness_drift') or info.get('secondary') or info.get('model')} "
          f"rho {info.get('rho', '')} {info['runtime_s']}s", flush=True)


def best(s, wellset):
    """best35: per run, copy the arm with the lowest CV Brier of well success, renamed best35."""
    import csv
    bench = Path(D(s, wellset)["bench"]); cvdir = WORK / "cv" / wellset / s; choice = {}
    for tag in TAGS:
        for f in range(4):
            cv = {}
            for arm in ("rk35", "cck35", "gb35"):
                p = cvdir / f"{arm}_{tag}_f{f}.json"
                if p.exists():
                    j = json.loads(p.read_text())
                    if j.get("cv_brier_success") is not None:
                        cv[arm] = j["cv_brier_success"]
            arm = min(cv, key=cv.get); choice[f"{tag}_f{f}"] = arm
            src, dst = bench / "scores" / f"{arm}_{tag}_f{f}", bench / "scores" / f"best35_{tag}_f{f}"
            shutil.rmtree(dst, ignore_errors=True); dst.mkdir(parents=True)
            sj = json.loads((src / "scores.json").read_text()); sj["results"]["best35"] = sj["results"].pop(arm) | {"chosen": arm}
            (dst / "scores.json").write_text(json.dumps(sj, indent=1))
            rows = list(csv.DictReader(open(src / "candidates.csv")))
            with open(dst / "candidates.csv", "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=[("best35" if c == arm else c) for c in rows[0]])
                w.writeheader(); [w.writerow({("best35" if k == arm else k): v for k, v in r.items()}) for r in rows]
    (cvdir / "best35_choice.json").write_text(json.dumps(choice, indent=1)); print("BEST35", s, wellset, json.dumps(choice), flush=True)


def all_runs(s, wellset, *arms):
    arms = arms or ("gb35", "rk35", "cck35")
    bench = Path(D(s, wellset)["bench"])
    for arm in arms:
        for tag in TAGS:
            for f in range(4):
                if (WORK / "cv" / wellset / s / f"{arm}_{tag}_f{f}.json").exists() and (bench / "scores" / f"{arm}_{tag}_f{f}" / "scores.json").exists():
                    continue
                fit(s, wellset, tag, f, arm)
    if set(("rk35", "cck35", "gb35")) <= set(arms) or not arms:
        best(s, wellset)


def selftest():
    """(1) Markov-1 collocated cokriging weights equal the brute-force (n+1) solve. (2) Conditioning by cokriging:
    mean and variance of realizations at targets match the cokriging mean and variance. (3) An informative secondary
    lowers the error vs simple kriging on a synthetic field."""
    rng = np.random.default_rng(0); n = 30; a = 80.0
    xy = rng.uniform(0, 200, (n, 2)); tg = rng.uniform(0, 200, (50, 2)); rho = 0.7
    Kinv = sk_solve(xy, a, NUGGET); W, q = sk_weights(xy, tg, a, NUGGET, Kinv); c, mu, var = cck_coef(q, rho)
    K = cov(np.sqrt(((xy[:, None] - xy[None]) ** 2).sum(-1)), a, NUGGET); err = 0.0
    for t in range(len(tg)):
        k = (1 - NUGGET) * np.exp(-3.0 * np.sqrt(((xy - tg[t]) ** 2).sum(-1)) / a)
        A = np.block([[K, rho * k[:, None]], [rho * k[None, :], np.ones((1, 1))]]); sol = np.linalg.solve(A, np.r_[k, rho])
        err = max(err, np.abs(sol[:n] - c[t] * W[t]).max(), abs(sol[n] - mu[t]))
    print("SELFTEST weights max abs diff", err)
    shp = (120, 120); ii, xx = np.meshgrid(np.arange(shp[0]), np.arange(shp[1]), indexing="ij")
    tgg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float); wi = rng.choice(tgg.shape[0], 40, replace=False); xyw = tgg[wi]
    Yt = gaussian_field(rng, shp, 40.0, NUGGET).ravel(); Zt = rho * Yt + np.sqrt(1 - rho ** 2) * rng.standard_normal(Yt.size)
    W, q = sk_weights(xyw, tgg, 40.0, NUGGET); c, mu, var = cck_coef(q, rho)
    Ys = c * (W @ Yt[wi]) + mu * Zt; Wsk = W @ Yt[wi]
    reals = []
    for _ in range(200):
        Yu = gaussian_field(rng, shp, 40.0, NUGGET).ravel(); Zu = rho * Yu + np.sqrt(1 - rho ** 2) * rng.standard_normal(Yu.size)
        reals.append(Ys + Yu - (c * (W @ Yu[wi]) + mu * Zu))
    reals = np.array(reals)
    print("SELFTEST sim mean vs cokriging: max abs", float(np.abs(reals.mean(0) - Ys).max()),
          "| var ratio (sim/cokriging, median over non-well cells)", float(np.median(reals.var(0)[var > 0.05] / var[var > 0.05])))
    print("SELFTEST MSE: simple kriging", float(np.mean((Wsk - Yt) ** 2)), "collocated cokriging", float(np.mean((Ys - Yt) ** 2)))


def gate():
    import gates
    rnd = dict(gates.BENCH); camp = {k: f"/tmp/camp34/{k}" for k in rnd}; res = {}
    for ws, bench in (("random", rnd), ("campaign", camp)):
        gates.BENCH = bench; r = {}
        for m in ("best35", "rk35", "cck35", "gb35"):
            r[f"pfn23_vs_{m}"] = gates.table("pfn23", m)
            r[f"{m}_vs_ik"] = gates.table(m, "ik_mapblk")
        hind = {}
        for sv in bench:
            hind[sv] = {}
            for n in COUNTS:
                cells = {m: r[f"pfn23_vs_{m}"][sv][n] for m in ("rk35", "cck35", "gb35")}
                mbest = min(cells, key=lambda m: cells[m]["ref_brier"]); hind[sv][n] = cells[mbest] | {"rival": mbest}
        r["pfn23_vs_best_in_hindsight"] = hind; res[ws] = r
    gates.BENCH = rnd
    p = {}
    for ws in res:
        t = res[ws]["pfn23_vs_best35"]
        p[ws] = {"P2_f3_5_15_sig_better": [bool(t["f3"][n]["sig_better"]) for n in (5, 15)],
                 "P3_parihaka_no_sig_diff": [not (t["parihaka"][n]["sig_better"] or t["parihaka"][n]["sig_worse"]) for n in COUNTS],
                 "P1_gap_closed_f3_40_300": {}}
        rr = res[ws]
        for n in (40, 300):
            ik = rr["best35_vs_ik"]["f3"][n]
            gap_ik = rr["pfn23_vs_best35"]["f3"][n]["delta"] + ik["delta"]          # (B2' - best35) + (best35 - ik) = B2' - ik
            p[ws]["P1_gap_closed_f3_40_300"][n] = {"B2_minus_ik": gap_ik, "B2_minus_best35": rr["pfn23_vs_best35"]["f3"][n]["delta"],
                                                   "share_closed": (1 - rr["pfn23_vs_best35"]["f3"][n]["delta"] / gap_ik) if gap_ik else None,
                                                   "rival_sig_better_than_ik": bool(ik["sig_better"])}
    res["predictions"] = p
    WORK.mkdir(exist_ok=True); (WORK / "gate35.json").write_text(json.dumps(res, indent=1, default=float))
    for ws in ("random", "campaign"):
        for sv in rnd:
            for n in COUNTS:
                b = res[ws]["pfn23_vs_best35"][sv][n]; h = res[ws]["pfn23_vs_best_in_hindsight"][sv][n]; ik = res[ws]["best35_vs_ik"][sv][n]
                print(f"GATE35 {ws:8s} {sv:8s} n{n:<3d} B2' {b['brier']:.3f} best35 {b['ref_brier']:.3f} d {b['delta']:+.3f} "
                      f"[{b['ci'][0]:+.3f}, {b['ci'][1]:+.3f}] | hindsight {h['rival']} d {h['delta']:+.3f} [{h['ci'][0]:+.3f}, {h['ci'][1]:+.3f}]"
                      f" | best35 vs ik {ik['delta']:+.3f} [{ik['ci'][0]:+.3f}, {ik['ci'][1]:+.3f}]", flush=True)
    print("PRED35", json.dumps(p, default=float), flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    {"fit": fit, "all": all_runs, "gate": gate, "selftest": selftest, "best": best}[cmd](*sys.argv[2:])
