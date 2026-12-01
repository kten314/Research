#!/usr/bin/env python3
"""Geology prior v4 (REGISTRY #20): 2-D thickness maps T (units of H) over one survey's extent, 256 x 256 cells.

Families: (a) Gaussian field (Matern-like spectrum, range 0.01-1 of the extent, anisotropy 1-5, nugget 0-0.3),
T = max(0, mu + sigma * field); (b) objects: channels, lobes, sheets with pinch-outs; (c) smooth trend x field;
(d) any of a-c cut by 0-6 faults that shift the mean by compartment; (e) sums of two families.
success = T >= 1 inside 4-connected components of >= 3 cells (~25 traces on an ~800-trace survey).
"""
import numpy as np
from scipy import ndimage

G = 256                      # cells across the survey's longer side
MIN_CELLS = 3
RANGES = dict(range_frac=(0.01, 1.0), aniso=(1.0, 5.0), nugget=(0.0, 0.3), mu=(-2.0, 2.0), sigma=(0.3, 3.0),
              n_channels=(1, 40), ch_width=(0.005, 0.15), sinuosity=(0.0, 0.3), obj_size=(0.02, 1.0), obj_tmax=(0.5, 4.0),
              n_faults=(0, 6))


def loguniform(rng, lo, hi):
    return float(np.exp(rng.uniform(np.log(lo), np.log(hi))))


def gaussian_field(rng, n=G):
    """unit-variance field with a Matern-like spectrum; generated on 2n and cropped to limit wrap-around."""
    m = 2 * n; L = loguniform(rng, *RANGES["range_frac"]) * n
    a = rng.uniform(*RANGES["aniso"]); th = rng.uniform(0, np.pi); nu = rng.choice([0.5, 1.5, 2.5])
    kx = np.fft.fftfreq(m)[:, None]; ky = np.fft.fftfreq(m)[None, :]
    u = kx * np.cos(th) + ky * np.sin(th); v = -kx * np.sin(th) + ky * np.cos(th)
    k2 = (u * L * 2 * np.pi) ** 2 + (v * L * 2 * np.pi / a) ** 2
    amp = (1 + k2) ** (-(nu + 1) / 2)
    f = np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((m, m))) * amp))[:n, :n]
    f = (f - f.mean()) / (f.std() + 1e-9)
    nug = rng.uniform(*RANGES["nugget"])
    return np.sqrt(1 - nug) * f + np.sqrt(nug) * rng.standard_normal((n, n))


def family_gauss(rng):
    return np.maximum(0, rng.uniform(*RANGES["mu"]) + loguniform(rng, *RANGES["sigma"]) * gaussian_field(rng))


def family_objects(rng):
    T = np.zeros((G, G)); y, x = np.mgrid[0:G, 0:G] / G
    kind = rng.choice(["channels", "lobes", "sheet"])
    if kind == "channels":
        th = rng.uniform(0, np.pi); u = x * np.cos(th) + y * np.sin(th); v = -x * np.sin(th) + y * np.cos(th)
        for _ in range(int(np.exp(rng.uniform(0, np.log(RANGES["n_channels"][1]))))):
            w = loguniform(rng, *RANGES["ch_width"]); s = rng.uniform(*RANGES["sinuosity"]); lam = rng.uniform(0.1, 1.0)
            c = rng.uniform(v.min(), v.max()) + s * np.sin(2 * np.pi * u / lam + rng.uniform(0, 6.3))
            T = np.maximum(T, rng.uniform(*RANGES["obj_tmax"]) * np.sqrt(np.clip(1 - ((v - c) / w) ** 2, 0, None)))
    elif kind == "lobes":
        for _ in range(rng.integers(1, 12)):
            cx, cy, r = rng.uniform(0, 1), rng.uniform(0, 1), loguniform(rng, *RANGES["obj_size"]) / 2
            e, th = rng.uniform(1, 3), rng.uniform(0, np.pi)
            uu = ((x - cx) * np.cos(th) + (y - cy) * np.sin(th)) / r; vv = (-(x - cx) * np.sin(th) + (y - cy) * np.cos(th)) / (r / e)
            T = np.maximum(T, rng.uniform(*RANGES["obj_tmax"]) * np.sqrt(np.clip(1 - uu ** 2 - vv ** 2, 0, None)))
    else:                                                     # sheet with a pinch-out edge
        th = rng.uniform(0, 2 * np.pi); d = (x - 0.5) * np.cos(th) + (y - 0.5) * np.sin(th)
        edge = rng.uniform(-0.5, 0.5) + 0.1 * gaussian_field(rng) * rng.uniform(0, 1)
        T = rng.uniform(*RANGES["obj_tmax"]) * np.clip((edge - d) / loguniform(rng, 0.02, 0.5), 0, 1)
    return T


def family_trend(rng):
    y, x = np.mgrid[0:G, 0:G] / G
    tr = rng.normal(0, 1) * (x - 0.5) + rng.normal(0, 1) * (y - 0.5) + rng.normal(0, 0.5) * ((x - 0.5) ** 2 + (y - 0.5) ** 2)
    return np.maximum(0, rng.uniform(*RANGES["mu"]) + loguniform(rng, *RANGES["sigma"]) * (tr / (tr.std() + 1e-9) + 0.5 * gaussian_field(rng)))


def faults(rng, T):
    y, x = np.mgrid[0:G, 0:G] / G; out = T.copy()
    for _ in range(rng.integers(RANGES["n_faults"][0], RANGES["n_faults"][1] + 1)):
        th, b = rng.uniform(0, np.pi), rng.uniform(-0.4, 0.4)
        side = ((x - 0.5) * np.cos(th) + (y - 0.5) * np.sin(th)) > b
        out = np.where(side, np.maximum(0, out + rng.normal(0, 0.7)), out)
    return out


def sample_map(rng):
    """-> (T, success) for one survey extent; T in units of H."""
    fam = rng.choice(["gauss", "objects", "trend", "mix"], p=[0.35, 0.3, 0.15, 0.2])
    one = {"gauss": family_gauss, "objects": family_objects, "trend": family_trend}
    if fam == "mix":
        a, b = rng.choice(list(one), 2, replace=False); T = one[a](rng) + one[b](rng) * rng.uniform(0.3, 1.0)
    else:
        T = one[fam](rng)
    if rng.random() < 0.4:
        T = faults(rng, T)
    return T.astype(np.float32), success_map(T)


def success_map(T):
    s = T >= 1; lab, n = ndimage.label(s)
    if n == 0:
        return s
    size = np.bincount(lab.ravel()); ok = size >= MIN_CELLS; ok[0] = False
    return ok[lab]
