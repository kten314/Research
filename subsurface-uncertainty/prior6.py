#!/usr/bin/env python3
"""Geology prior v6 (REGISTRY #25, stage C0) = prior v4 + a 'thin extensive sheet' family.

Motivation (#24 exploratory): Parihaka's successful wells are thin (median net/H 1.2-1.4) yet sit inside large, contiguous
successful areas; in prior v4 thin successes mostly occur at body edges. The new family makes laterally extensive bodies
whose thickness stays just above the threshold. prior6.install() makes prior4.sample_map draw from v6, so every
consumer (prior5 features, pfn21/pfn23 task generators, prior checks) uses v6 without code changes.
"""
import numpy as np
from scipy import ndimage
import prior4

_V4 = prior4.sample_map
W6 = {"v4": 0.75, "thin_sheet": 0.25}          # family weights in v6


def family_thin_sheet(rng):
    """extensive bodies of near-threshold thickness: body = long-range field above a quantile; T inside ~ 0.9-1.8 H."""
    G = prior4.G
    shape = prior4.gaussian_field(rng)                                  # body outline (range drawn as in v4; long ranges favoured below)
    if rng.random() < 0.7:                                              # favour large, smooth bodies
        shape = ndimage.gaussian_filter(shape, prior4.loguniform(rng, 4, 24)); shape = (shape - shape.mean()) / (shape.std() + 1e-9)
    cover = rng.uniform(0.1, 0.7)
    body = shape > np.quantile(shape, 1 - cover)
    base = rng.uniform(1.0, 1.4); amp = prior4.loguniform(rng, 0.05, 0.4)
    inner = base + amp * prior4.gaussian_field(rng)
    edge = prior4.loguniform(rng, 1.0, 12.0)                            # taper width (cells) from the body margin
    dist = ndimage.distance_transform_edt(body)
    T = np.where(body, np.minimum(1.0, dist / edge) * 0.25 + 0.75, 0.0) * inner
    T = np.maximum(0, T + (~body) * rng.uniform(0, 0.6) * np.maximum(0, prior4.gaussian_field(rng)))   # thin, sub-threshold background
    return T


def sample_map(rng):
    if rng.random() < W6["thin_sheet"]:
        T = family_thin_sheet(rng)
        if rng.random() < 0.4:
            T = prior4.faults(rng, T)
        return T.astype(np.float32), prior4.success_map(T)
    return _V4(rng)


def install():
    prior4.sample_map = sample_map
