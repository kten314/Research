#!/usr/bin/env python3
"""Synthetic survey generator v2 (REGISTRY #17): a broad, randomized family of surveys for training a
model that has to work on surveys it has never seen.

Each survey draws its own geology and acquisition from wide priors:
  * layer-cake background: 15-60 layers whose thickness varies laterally on long length scales,
    heavy-tailed impedance steps + compaction, several series of fine laminations
  * a binary TARGET built from one or two of:
      unit     - a formation whose thickness varies, pinches out and is truncated by an erosion surface
      valley   - an incised valley (erosional base) cut through the layers along a sinuous path, partly filled
      channels - a belt of stacked sinuous channels
      lobes    - lens-shaped lobes at about one level
  * target impedance contrast drawn in [-15%, +15%] of its surroundings (sign and size random, so amplitude is
    sometimes a good guide to the target and sometimes useless) plus internal heterogeneity
  * non-target bright events (thin hard or soft beds, patchy), so "bright" does not mean "target"
  * structure: regional dip, folds, 0-6 normal faults with tapering throw, imaging damage near faults
  * band-limited (Ormsby) wavelet with random corners, optional low-frequency energy, laterally correlated noise
Everything is drawn from the rng seeded by (seed, index); parameters go to meta.json.

Output per survey (same layout as synthetic_lab.py, so the audit/wells/kriging/scoring code runs unchanged):
  seismic.npy float32 (il, xl, z), labels.npy int8 (0 background, 1 target), fault_block.npy, imaging_quality.npy,
  audit.toml, meta.json

Usage: python synthetic_lab2.py --out synth2 --n 200 --seed 17 [--shape 192 192 256]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy import ndimage
from scipy.signal import fftconvolve

SAMPLE_TO_TRACE = 0.4


def smooth(rng, shape, sigma, amp=1.0):
    f = ndimage.gaussian_filter(rng.standard_normal(shape), sigma, mode="wrap")
    f -= f.mean()
    return amp * f / (f.std() + 1e-9)


def shift_down(vol, shift):
    nz = vol.shape[2]
    k = np.arange(nz)[None, None, :] - np.rint(shift).astype(np.int32)
    return np.take_along_axis(vol, np.clip(k, 0, nz - 1), axis=2)


def ormsby(f1, f2, f3, f4, dt=0.004, half=48):
    t = np.arange(-half, half + 1) * dt
    def term(f): return (np.pi * f) ** 2 * np.sinc(f * t) ** 2
    w = (term(f4) - term(f3)) / (f4 - f3) - (term(f2) - term(f1)) / (f2 - f1)
    w *= np.hanning(len(t))
    return w / np.abs(w).max()


def sample_params(rng):
    types = ["unit", "valley", "channels", "lobes"]
    k = rng.choice([1, 2], p=[0.6, 0.4])
    f1 = rng.uniform(1.0, 10); f2 = f1 + rng.uniform(2, 8); f3 = rng.uniform(20, 62)
    return dict(
        n_layers=int(rng.integers(15, 61)), layer_step=float(rng.uniform(0.03, 0.12)), layer_tail=float(rng.uniform(1.5, 5.0)), layer_corr_len=float(rng.uniform(40, 250)), layer_var=float(rng.uniform(0.05, 0.4)),
        target_types=[str(t) for t in rng.choice(types, size=k, replace=False)],
        target_thick=float(np.exp(rng.uniform(np.log(8), np.log(130)))),   # characteristic thickness (samples)
        target_depth_rel=float(rng.uniform(0.0, 0.85)),
        target_contrast=float(rng.uniform(-0.15, 0.15)), target_hetero=float(rng.uniform(0.0, 0.08)),
        n_bright=int(rng.integers(0, 5)), bright_contrast=float(rng.uniform(0.04, 0.15)),
        dip=[float(rng.uniform(-0.2, 0.2)), float(rng.uniform(-0.2, 0.2))], fold_amp=float(rng.uniform(0, 25)),
        fold_len=float(rng.uniform(30, 120)), n_faults=int(rng.choice([0, 0, 1, 2, 3, 4, 6])),
        throw=[0.0, float(rng.uniform(5, 35))], damage=float(rng.uniform(0, 0.4)),
        wavelet=[float(f1), float(f2), float(f3), float(f3 + rng.uniform(10, 30))],
        low_freq=float(rng.choice([0.0, 0.0, rng.uniform(0.2, 1.2)])), noise=float(rng.uniform(0.02, 0.2)),
        noise_lat=float(rng.uniform(1.5, 5.0)), lam_amp=float(rng.uniform(0.01, 0.08)), lam_series=int(rng.integers(2, 6)), lam_lat=float(rng.uniform(0.05, 0.5)),
    )


def build(rng, n_il, n_xl, n_z, p):
    pad = 120
    nzf = n_z + pad
    il, xl = np.meshgrid(np.arange(n_il, dtype=np.float32), np.arange(n_xl, dtype=np.float32), indexing="ij")
    k = np.arange(nzf, dtype=np.float32)[None, None, :]
    # ---- layer-cake (flat coordinates) --------------------------------------------------------
    L = p["n_layers"]
    w = rng.dirichlet(np.full(L, 2.0)) * nzf * 1.15
    tops = np.zeros((L + 1, n_il, n_xl), np.float32)
    for i in range(L):
        th = w[i] * (1 + p["layer_var"] * smooth(rng, (n_il, n_xl), p["layer_corr_len"] / 3))
        tops[i + 1] = tops[i] + np.clip(th, 0.3, None)
    layer = np.zeros((n_il, n_xl, nzf), np.int16)
    for i in range(1, L + 1):
        layer += (k >= tops[i][..., None]).astype(np.int16)
    layer = np.minimum(layer, L - 1)
    imp_layer = 6.0 + np.cumsum(p["layer_step"] * rng.standard_t(p["layer_tail"], L))   # heavy-tailed contrasts; compaction: 0.003 * k
    imp = imp_layer[layer].astype(np.float32) + 0.003 * k
    imp *= 1 + p["layer_var"] * 0.05 * smooth(rng, (n_il, n_xl), 60)[..., None]
    target = np.zeros(imp.shape, bool)
    zc = pad * 0.5 + p["target_depth_rel"] * n_z          # target level in flat coordinates (structure adds 0-108 samples)
    T = p["target_thick"]
    meta_t = []
    for typ in p["target_types"]:
        if typ == "unit":
            th = T * np.clip(1 + 0.8 * smooth(rng, (n_il, n_xl), rng.uniform(30, 90)) + rng.uniform(-0.6, 0.3), 0, None)
            top = zc - 0.5 * T + 0.3 * T * smooth(rng, (n_il, n_xl), 80)
            ero = top + th * np.clip(rng.uniform(-0.6, 0.5) + 0.4 * smooth(rng, (n_il, n_xl), 50), 0, 0.9)   # upper part eroded in places
            m = (k >= ero[..., None]) & (k < (top + th)[..., None])   # below erosion surface, inside unit
            target |= m
        elif typ == "valley":
            az = rng.uniform(0, np.pi); u = np.cos(az) * il + np.sin(az) * xl; v = -np.sin(az) * il + np.cos(az) * xl
            c0 = v.min() + rng.uniform(0.25, 0.75) * (v.max() - v.min())
            centre = c0 + rng.uniform(10, 40) * np.sin(2 * np.pi * u / rng.uniform(150, 400) + rng.uniform(0, 6.3))
            width = rng.uniform(20, 70); depth = 1.5 * T
            d = np.clip(1 - ((v - centre) / width) ** 2, 0, None)
            base = zc - 0.5 * T + depth * np.sqrt(d)   # erosional base cut down from the valley's top level
            fill_top = base - depth * np.sqrt(d) * rng.uniform(0.4, 1.0)
            m = (k < base[..., None]) & (k >= fill_top[..., None]) & (d[..., None] > 0)
            target |= m
        elif typ == "channels":
            nch = int(rng.integers(3, 13)); az = rng.uniform(0, np.pi)
            for _ in range(nch):
                u = np.cos(az) * il + np.sin(az) * xl; v = -np.sin(az) * il + np.cos(az) * xl
                c = v.min() + rng.uniform(0.1, 0.9) * (v.max() - v.min()) + rng.uniform(8, 30) * np.sin(2 * np.pi * u / rng.uniform(60, 200) + rng.uniform(0, 6.3))
                wd = rng.uniform(6, 25); dpt = T * rng.uniform(0.3, 0.8)
                d = np.clip(1 - ((v - c) / wd) ** 2, 0, None); z0 = zc + rng.uniform(-1.5, 1.5) * T
                target |= (k >= (z0 - 0.3 * dpt * np.sqrt(d))[..., None]) & (k < (z0 + 0.7 * dpt * np.sqrt(d))[..., None]) & (d[..., None] > 0.02)
        elif typ == "lobes":
            for _ in range(int(rng.integers(2, 7))):
                ci, cx = rng.uniform(0, n_il), rng.uniform(0, n_xl); a, b = rng.uniform(25, 90), rng.uniform(15, 60)
                ang = rng.uniform(0, np.pi); du = (il - ci) * np.cos(ang) + (xl - cx) * np.sin(ang); dv = -(il - ci) * np.sin(ang) + (xl - cx) * np.cos(ang)
                d = np.clip(1 - (du / a) ** 2 - (dv / b) ** 2, 0, None); z0 = zc + rng.uniform(-1.5, 1.5) * T
                th = T * rng.uniform(0.3, 0.9) * np.sqrt(d)
                target |= (k >= (z0 - 0.5 * th)[..., None]) & (k < (z0 + 0.5 * th)[..., None]) & (d[..., None] > 0)
        meta_t.append(typ)
    # target rock: contrast relative to the local background, plus internal heterogeneity
    het = ndimage.gaussian_filter(rng.standard_normal(imp.shape).astype(np.float32), (6, 6, 1.0)); het /= het.std() + 1e-9
    imp = np.where(target, imp * (1 + p["target_contrast"] + p["target_hetero"] * het), imp)
    # non-target bright events: thin beds of very different impedance, laterally patchy
    for _ in range(p["n_bright"]):
        z0 = rng.uniform(0.5 * pad, nzf - 10); th = rng.uniform(1.5, 4)
        z0 = z0 + 3 * smooth(rng, (n_il, n_xl), 60)
        patch = smooth(rng, (n_il, n_xl), rng.uniform(15, 60)) > rng.uniform(-1.0, 1.0)
        m = (k >= z0[..., None]) & (k < (z0 + th)[..., None]) & patch[..., None] & ~target
        imp = np.where(m, imp * (1 + rng.choice([-1, 1]) * p["bright_contrast"]), imp)
    for _ in range(p["lam_series"]):   # fine layering, each series with its own slow lateral amplitude change
        lam = ndimage.gaussian_filter1d(rng.standard_normal(nzf), rng.uniform(0.7, 2.0)).astype(np.float32)
        la = 1 + p["lam_lat"] * smooth(rng, (n_il, n_xl), rng.uniform(20, 80)).astype(np.float32)
        imp *= 1 + p["lam_amp"] / np.sqrt(p["lam_series"]) * la[..., None] * (lam / lam.std())[None, None, :]
    # ---- structure: dip + folds, then faults ----------------------------------------------------
    shift = p["dip"][0] * il + p["dip"][1] * xl + smooth(rng, (n_il, n_xl), p["fold_len"] / 2, p["fold_amp"])
    shift -= shift.min()
    shift = np.minimum(shift, pad * 0.9)
    imp, target = shift_down(imp, shift[..., None]), shift_down(target, shift[..., None])
    block = np.zeros(imp.shape, np.int16); zone = np.zeros(imp.shape, bool); faults = []
    for fi in range(p["n_faults"]):
        strike = rng.uniform(0, np.pi); c = (rng.uniform(0.2, 0.8) * n_il, rng.uniform(0.2, 0.8) * n_xl)
        dip = np.radians(rng.uniform(55, 75)); tmax = rng.uniform(*p["throw"]); half = rng.uniform(0.6, 1.5) * max(n_il, n_xl)
        along = (il - c[0]) * np.cos(strike) + (xl - c[1]) * np.sin(strike)
        thr = tmax * np.clip(1 - (along / half) ** 2, 0, None)
        dist = (il - c[0]) * np.cos(strike + np.pi / 2) + (xl - c[1]) * np.sin(strike + np.pi / 2)
        signed = dist[..., None] - SAMPLE_TO_TRACE * (k - nzf / 2) / np.tan(dip)
        hw = signed > 0
        s3 = np.where(hw, thr[..., None], 0.0)
        imp, target = shift_down(imp, s3), shift_down(target, s3)
        block += (hw * (1 << fi)).astype(np.int16); zone |= (np.abs(signed) < 1.5) & (thr[..., None] > 0.5)
        faults.append(dict(strike_deg=float(np.degrees(strike)), max_throw=float(tmax)))
    # ---- seismic ---------------------------------------------------------------------------------
    li = np.log(np.maximum(imp, 1e-3))
    refl = np.diff(li, axis=2, prepend=li[..., :1]) / 2
    seis = fftconvolve(refl, ormsby(*p["wavelet"])[None, None, :], mode="same")
    if p["low_freq"] > 0:   # low-frequency energy (e.g. relative impedance / weak low-cut in processing)
        lf = ndimage.gaussian_filter1d(li - ndimage.gaussian_filter1d(li, 25, axis=2), 4, axis=2)
        seis += p["low_freq"] * seis.std() / (lf.std() + 1e-9) * lf
    quality = np.ones((n_il, n_xl), np.float32)
    if p["damage"] > 0 and p["n_faults"]:
        near = ndimage.gaussian_filter(zone.any(2).astype(np.float32), 3)
        quality = np.clip(1 - p["damage"] * near / (near.max() + 1e-9), 0.2, 1)
    seis = quality[..., None] * seis + (1 - quality[..., None]) * ndimage.gaussian_filter(seis, (2, 2, 1))
    nl = p["noise_lat"]
    noise = ndimage.gaussian_filter(rng.standard_normal(seis.shape).astype(np.float32), (nl, nl, 1.0))
    noise = fftconvolve(noise, ormsby(*p["wavelet"])[None, None, :], mode="same")
    seis = seis + (p["noise"] + 0.3 * (1 - quality[..., None])) * seis.std() / (noise.std() + 1e-9) * noise
    z0 = pad // 2
    sl = (slice(None), slice(None), slice(z0, z0 + n_z))
    seis = seis[sl]; seis = (seis / seis.std()).astype(np.float32)
    return seis, target[sl].astype(np.int8), block[sl], quality, dict(target_types=meta_t, faults=faults)


AUDIT_TOML = """[decision]
net_thickness_samples = {H}
min_footprint_traces = 25
candidate_spacing_traces = 10
eval_window_samples = [0, -1]
[parihaka]
class_names = ["Background", "Target"]
sand_prone = ["Target"]
mixed = []
axis_order = "ilxlz"
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True); ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--start", type=int, default=0); ap.add_argument("--seed", type=int, default=17)
    ap.add_argument("--shape", type=int, nargs=3, default=[192, 192, 256])
    a = ap.parse_args()
    for r in range(a.start, a.start + a.n):
        rng = np.random.default_rng([a.seed, r])
        p = sample_params(rng)
        seis, lab, block, q, m = build(rng, *a.shape, p)
        d = Path(a.out) / f"s{r:04d}"; d.mkdir(parents=True, exist_ok=True)
        np.save(d / "seismic.npy", seis); np.save(d / "labels.npy", lab)
        np.save(d / "fault_block.npy", block); np.save(d / "imaging_quality.npy", q)
        (d / "audit.toml").write_text(AUDIT_TOML.format(H=20))
        (d / "meta.json").write_text(json.dumps(dict(params=p, seed=[a.seed, r], shape=a.shape, **m), indent=1))
        print(f"[synth2] {d.name}: target {lab.mean():.1%} of voxels, types {m['target_types']}, faults {len(m['faults'])}", flush=True)


if __name__ == "__main__":
    main()
