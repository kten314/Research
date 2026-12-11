"""Learned recalibration of kriging uncertainty (REGISTRY #12).

The map benchmark's thickness standard deviation is a function of distance to wells only. Here it is multiplied by
exp(f(x) / 2), with f linear in features that describe the geology between a trace and the wells:
  log(1 + distance to the nearest well), lineament between the trace and that well (0/1), and standardized seismic
  attributes (bright-sample count, RMS, gradient of the envelope-peak time).
f is fitted by Gaussian likelihood of the kriging residuals on the *training* folds' blocks, each re-kriged blind
(from the wells outside the block and its buffer, the same distances as the test), against the dense labels there.
The test fold is never used. Information regime: dense labels outside the test fold, as the U-Net (spec §9.4).
"""
from __future__ import annotations

import numpy as np
from scipy import ndimage
from scipy.optimize import minimize

FEATURES = ["log_dist", "lineament_between", "bright_samples", "rms", "grad_envelope_peak_t"]


def lineament_between(hi, ti, tx, wi, wx, crossings=3, n_samp=48):
    """For each target trace, does the straight path to its nearest well cross >= `crossings` high-lineament traces?
    (Same rule as scoring.py's covariate, with a fixed number of samples per path for speed.)"""
    d2 = (ti[:, None] - wi[None, :]) ** 2 + (tx[:, None] - wx[None, :]) ** 2
    nn = d2.argmin(1); dist = np.sqrt(d2[np.arange(len(ti)), nn])
    t = np.linspace(0, 1, n_samp)[None, :]
    pi = np.rint(ti[:, None] + t * (wi[nn][:, None] - ti[:, None])).astype(int)
    px = np.rint(tx[:, None] + t * (wx[nn][:, None] - tx[:, None])).astype(int)
    # samples per trace crossed along the path ~ path length / n_samp
    hits = hi[pi, px].mean(1) * np.maximum(dist, 1)
    return dist, (hits >= crossings).astype(float)


def feature_maps(attr_dir, shape):
    from baseline_ik import load_attributes
    m = load_attributes(attr_dir, ["bright_samples", "rms", "envelope_peak_t"])
    g = ndimage.gaussian_gradient_magnitude(m["envelope_peak_t"], 3.0)
    g = (g - g.mean()) / (g.std() + 1e-12)
    return {"bright_samples": m["bright_samples"], "rms": m["rms"], "grad_envelope_peak_t": g}


def features(ti, tx, wi, wx, hi, fmaps, chunk=40000):
    parts = [lineament_between(hi, ti[k:k + chunk], tx[k:k + chunk], wi, wx) for k in range(0, len(ti), chunk)]
    dist, lb = np.concatenate([p[0] for p in parts]), np.concatenate([p[1] for p in parts])
    X = np.column_stack([np.log1p(dist), lb] + [fmaps[k][ti, tx] for k in FEATURES[2:]])
    return X


def fit(X, r, s, l2=0.01):
    """theta minimizing the Gaussian NLL of residuals r with sd s * exp(f/2), f = theta0 + X_std @ theta1."""
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Z = (X - mu) / sd
    s2 = np.maximum(s, 0.5) ** 2
    def nll(th):
        f = th[0] + Z @ th[1:]
        v = s2 * np.exp(f)
        val = 0.5 * np.mean(np.log(v) + r ** 2 / v) + l2 * np.sum(th[1:] ** 2)
        g_f = 0.5 * (1 - r ** 2 / v)
        grad = np.concatenate([[g_f.mean()], Z.T @ g_f / len(r) + 2 * l2 * th[1:]])
        return val, grad
    res = minimize(nll, np.zeros(Z.shape[1] + 1), jac=True, method="L-BFGS-B")
    return {"theta": res.x.tolist(), "mu": mu.tolist(), "sd": sd.tolist(), "nll": float(res.fun),
            "nll_unscaled": float(nll(np.zeros(Z.shape[1] + 1))[0]), "features": FEATURES}


def multiplier(model, X, lo=0.25, hi=6.0):
    th = np.array(model["theta"]); Z = (X - np.array(model["mu"])) / np.array(model["sd"])
    return np.clip(np.exp(0.5 * (th[0] + Z @ th[1:])), lo, hi)


def train(xy, t_w, t_true, split, fold, rng_a, nugget, a_t, lineament, attr_dir, n_sample=30000, seed=0):
    """Re-krige every training-fold block blind and fit the sd model. Returns (model, diagnostics)."""
    from baseline_ik import ok_weights, ok_variance
    n_il, n_xl = t_true.shape
    hi = lineament > np.percentile(lineament, 90)
    fmaps = feature_maps(attr_dir, (n_il, n_xl))
    buf = int(split["buffer_traces"])
    test = [b for b in split["blocks"] if b["fold"] == fold]
    tmask = np.zeros((n_il, n_xl), bool)
    for b in test:
        tmask[max(0, b["il0"] - buf):b["il1"] + buf, max(0, b["xl0"] - buf):b["xl1"] + buf] = True
    il, xl = xy[:, 0].astype(int), xy[:, 1].astype(int)
    Xs, rs, ss, zs = [], [], [], []
    rng = np.random.default_rng([seed, fold, 31])
    for b in split["blocks"]:
        if b["fold"] == fold:
            continue
        near = (il >= b["il0"] - buf) & (il < b["il1"] + buf) & (xl >= b["xl0"] - buf) & (xl < b["xl1"] + buf)
        keep = ~near
        if keep.sum() < 2:
            continue
        ii, xx = np.meshgrid(np.arange(b["il0"], b["il1"]), np.arange(b["xl0"], b["xl1"]), indexing="ij")
        ok = ~tmask[ii, xx]                     # never use traces inside the test fold's buffer
        ti, tx = ii[ok], xx[ok]
        if ti.size == 0:
            continue
        k = rng.choice(ti.size, min(ti.size, max(200, n_sample // 12)), replace=False)
        ti, tx = ti[k], tx[k]
        tg = np.column_stack([ti, tx]).astype(float)
        m = ok_weights(xy[keep], tg, a_t, nugget) @ t_w[keep]
        s = np.sqrt(ok_variance(xy[keep], tg, a_t, nugget, float(t_w[keep].var()) or 1.0))
        r = t_true[ti, tx] - np.clip(m, 0, None)
        Xs.append(features(ti, tx, il[keep], xl[keep], hi, fmaps)); rs.append(r); ss.append(s)
        zs.append(r / np.maximum(s, 0.5))
    X, r, s = np.concatenate(Xs), np.concatenate(rs), np.concatenate(ss)
    model = fit(X, r, s)
    z = np.concatenate(zs)
    model["train_traces"] = int(len(r))
    model["train_abs_z_median_before"] = float(np.median(np.abs(z)))
    model["train_abs_z_median_after"] = float(np.median(np.abs(r / (np.maximum(s, 0.5) * multiplier(model, X)))))
    return model, hi, fmaps
