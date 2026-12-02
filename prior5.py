#!/usr/bin/env python3
"""Geology prior v5 (REGISTRY #21, milestone B2) = prior v4 maps + K label-free 'seismic feature' channels whose
relationship to the target is random from map to map (none, weak, strong; monotone or not; blurred; mis-tied).

Real features are whitened principal components of a label-free encoder (#18), so the synthetic channels are also
whitened principal components (PCA over the survey rectangle, each component scaled to unit variance).
"""
import numpy as np
from scipy import ndimage
import prior4

K = 8
P_NONE = 0.25                     # share of maps whose features carry no information about the target


def _field(rng, n=64):
    """cheap nuisance field: Matern-like field on n x n, bilinearly upsampled to the prior grid."""
    f = prior4.gaussian_field(rng, n)
    return ndimage.zoom(f, prior4.G / n, order=1)


def _response(rng, T):
    """one random 'seismic response' of the thickness map: blur, mis-tie shift, transform."""
    G = prior4.G
    x = ndimage.gaussian_filter(T, prior4.loguniform(rng, 0.5, 13.0))
    x = ndimage.shift(x, rng.normal(0, rng.uniform(0, 0.01) * G, 2), order=1, mode="nearest")
    kind = rng.choice(["linear", "log", "saturate", "threshold", "bump"])
    if kind == "log":
        x = np.log1p(x)
    elif kind == "saturate":
        x = np.tanh(x / prior4.loguniform(rng, 0.3, 3.0))
    elif kind == "threshold":
        x = 1 / (1 + np.exp(-(x - rng.uniform(0.3, 2.0)) / prior4.loguniform(rng, 0.05, 0.5)))
    elif kind == "bump":                                    # non-monotone: strongest at an intermediate thickness
        t0 = rng.uniform(0.3, 2.5); x = np.exp(-((x - t0) / prior4.loguniform(rng, 0.2, 1.5)) ** 2)
    return x * (1 if rng.random() < 0.5 else -1)


def _z(x):
    return (x - x.mean()) / (x.std() + 1e-9)


def sample_features(rng, T, ext):
    """-> (K, G, G) float32 features for map T; ext = (e_il, e_xl) survey rectangle (fractions of the grid) over which
    the PCA and standardisation are done, as for a real survey. Also returns the map's signal fraction rho."""
    G = prior4.G
    rho = 0.0 if rng.random() < P_NONE else rng.uniform(0, 0.9)
    q = rng.uniform(0, 1)                                        # share of informative channels (before mixing)
    shared = _field(rng); c = rng.uniform(0, 0.8) if rng.random() < 0.5 else 0.0
    ch = []
    for _ in range(K):
        noise = _z(np.sqrt(1 - c) * _z(_field(rng)) + np.sqrt(c) * _z(shared))
        if rho > 0 and rng.random() < q:
            r = rho * rng.uniform(0.3, 1.0)
            ch.append(np.sqrt(r) * _z(_response(rng, T)) + np.sqrt(1 - r) * noise)
        else:
            ch.append(noise)
    F = np.stack(ch).reshape(K, -1)
    m = np.zeros((G, G), bool); m[:max(1, int(ext[0] * G)), :max(1, int(ext[1] * G))] = True; mv = m.ravel()
    Fm = F[:, mv]; mu = Fm.mean(1, keepdims=True); Fc = Fm - mu
    w, V = np.linalg.eigh(Fc @ Fc.T / Fc.shape[1]); V = V[:, ::-1]; w = np.maximum(w[::-1], 1e-9)
    P = (V.T @ (F - mu)) / np.sqrt(w)[:, None]                  # whitened PCs over the survey rectangle
    P *= np.where(rng.random(K) < 0.5, 1, -1)[:, None]           # PC signs are arbitrary
    return P.reshape(K, G, G).astype(np.float32), rho
