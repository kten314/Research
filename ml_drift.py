"""Analog-trained ML drift for map kriging (REGISTRY #13).

A gradient-boosted regressor predicts net reservoir thickness per trace from seismic attribute maps only
(no coordinates), trained on the dense labels of the non-test folds outside the test fold's buffer. Kriging then
interpolates only the wells' residuals from this drift. Information regime: dense labels outside the test fold,
as the U-Net (spec §9.4).
"""
from __future__ import annotations

import numpy as np
from scipy import ndimage

ATTRS = ["bright_samples", "bright_center_t", "rms", "envelope_peak_t"]
SIGMAS = [0, 8, 32]


def feature_stack(attr_dir):
    from baseline_ik import load_attributes
    m = load_attributes(attr_dir, ATTRS)
    feats, names = [], []
    for a in ATTRS:
        for s in SIGMAS:
            feats.append(m[a] if s == 0 else ndimage.gaussian_filter(m[a], s, mode="nearest")); names.append(f"{a}_s{s}")
    return np.stack(feats, -1), names


def train(attr_dir, t_true, split, fold, seed=0, n_max=150_000, ranges=None, nugget=0.0):
    """Returns (drift map (n_il, n_xl), info). Training traces: all traces outside the test fold's blocks + buffer."""
    from sklearn.ensemble import HistGradientBoostingRegressor
    F, names = feature_stack(attr_dir)
    n_il, n_xl = t_true.shape
    buf = int(split["buffer_traces"])
    excl = np.zeros((n_il, n_xl), bool)
    for b in split["blocks"]:
        if b["fold"] == fold:
            excl[max(0, b["il0"] - buf):b["il1"] + buf, max(0, b["xl0"] - buf):b["xl1"] + buf] = True
    ii, xx = np.nonzero(~excl)
    rng = np.random.default_rng([seed, fold, 1313])
    k = rng.choice(ii.size, min(ii.size, n_max), replace=False)
    X, y = F[ii[k], xx[k]], t_true[ii[k], xx[k]]
    mk = lambda: HistGradientBoostingRegressor(early_stopping=True, validation_fraction=0.1, random_state=seed)
    # out-of-block residual variance (sill): leave-one-block-out over the training blocks' traces, since in-sample
    # residuals are far too small (spatially correlated traces); traces outside every block have no group -> train only
    blk = np.full((n_il, n_xl), -1, int)
    for j, b in enumerate(split["blocks"]):
        blk[b["il0"]:b["il1"], b["xl0"]:b["xl1"]] = j
    g = blk[ii[k], xx[k]]
    oof = np.full(y.size, np.nan)
    groups = [j for j in np.unique(g) if j >= 0]
    for chunk in np.array_split(np.array(groups), 4):      # 4 groups of blocks
        te = np.isin(g, chunk)
        if te.any() and (~te).sum() > 100:
            oof[te] = mk().fit(X[~te], y[~te]).predict(X[te])
    ok = np.isfinite(oof)
    model = mk().fit(X, y)
    D = np.clip(model.predict(F.reshape(-1, F.shape[-1])).reshape(n_il, n_xl), 0, None)
    res_in = y - D[ii[k], xx[k]]
    res_oof = y[ok] - np.clip(oof[ok], 0, None)
    info = {"n_train": int(k.size), "features": names, "n_iter": int(model.n_iter_),
            "train_r2_in_sample": float(1 - res_in.var() / y.var()),
            "train_r2_out_of_block": float(1 - res_oof.var() / y[ok].var()),
            "sill_residual_train": float(res_oof.var()), "sill_thickness_train": float(y.var())}
    if ranges:   # REGISTRY #16: residual range from the out-of-block residual field, not from the few wells
        info.update(residual_range(ii[k][ok], xx[k][ok], res_oof, g[ok], chunk_of={j: c for c, ch in
                    enumerate(np.array_split(np.array(groups), 4)) for j in ch}, ranges=ranges, nugget=nugget, seed=seed))
    return D, info


def residual_range(i, x, r, g, chunk_of, ranges, nugget, seed=0, n_pts=6000, n_bins=15):
    """Empirical semivariogram of out-of-block residuals (pairs predicted by the same held-out model only),
    then the exponential model of baseline_ik.cov with sill = residual variance and the given relative nugget,
    range picked from `ranges` by pair-weighted least squares. Lags only up to the largest within-group distance."""
    rng = np.random.default_rng([seed, 1616])
    sel = rng.choice(r.size, min(r.size, n_pts), replace=False)
    i, x, r, c = i[sel].astype(float), x[sel].astype(float), r[sel], np.array([chunk_of[j] for j in g[sel]])
    hs, gs = [], []
    for cc in np.unique(c):
        m = np.flatnonzero(c == cc)
        if m.size < 2: continue
        a, b = np.triu_indices(m.size, 1)
        h = np.hypot(i[m][a] - i[m][b], x[m][a] - x[m][b]); hs.append(h); gs.append(0.5 * (r[m][a] - r[m][b]) ** 2)
    h, gm = np.concatenate(hs), np.concatenate(gs)
    edges = np.quantile(h, np.linspace(0, 1, n_bins + 1)); idx = np.clip(np.searchsorted(edges, h, "right") - 1, 0, n_bins - 1)
    hb = np.array([h[idx == b].mean() for b in range(n_bins)]); gb = np.array([gm[idx == b].mean() for b in range(n_bins)])
    nb = np.bincount(idx, minlength=n_bins).astype(float); sill = float(r.var())
    sse = {float(a_): float((nb * (gb - sill * (1 - (1 - nugget) * np.exp(-3 * hb / a_))) ** 2).sum()) for a_ in ranges}
    best = min(sse, key=sse.get)
    return {"range_residual_oob": best, "variogram_lag": [round(float(v), 1) for v in hb],
            "variogram_gamma": [round(float(v), 2) for v in gb], "variogram_sse": sse, "max_lag": float(h.max())}
