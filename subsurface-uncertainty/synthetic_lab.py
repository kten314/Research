#!/usr/bin/env python3
"""Synthetic truth lab: 3D geology with known faults, channels and pinch-outs, plus seismic.

Why: on Parihaka the "truth" is one interpreter's labels and the faults barely overlap the
reservoir, so the thesis (does uncertainty track geology beyond distance?) cannot be tested
well there. Here every voxel's truth is known, and the things that break distance-based
methods are put in on purpose:
  * normal faults with throw that tapers to zero at the fault tips (offset reservoir, juxtaposition)
  * meandering channel sands (the reservoir) in a channel interval
  * a sheet sand that thins to nothing (a pinch-out, ending below seismic tuning thickness)
  * imaging damage near faults and an optional "gas cloud" that dims the seismic

Each realization is written in the same layout as the Parihaka files, so parihaka_audit.py and
everything after it run unchanged:
  seismic.npy (il, xl, z) float32     labels.npy (il, xl, z) int8      porosity.npy float32
  fault_block.npy (il, xl, z) int16   (compartment id from which side of each fault a voxel is)
  fault_zone.npy (il, xl, z) bool     (within ~1.5 traces of a fault plane)
  imaging_quality.npy (il, xl) float32 (1 = clean, lower = damaged)
  audit.toml (config for parihaka_audit.py)   meta.json (all parameters + fault geometry)

Usage:
  python synthetic_lab.py --out synth --n 4 --scenario faulted --seed 1
  python run_audit.py   # or: python parihaka_audit.py --seismic synth/r000/seismic.npy \
                        #        --labels synth/r000/labels.npy --config synth/r000/audit.toml --out ...
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy import ndimage
from scipy.signal import fftconvolve

CLASSES = ["Background mudstone", "Channel sand", "Sheet sand", "Basement"]
MUD, CHAN, SHEET, BASE = 0, 1, 2, 3
SAMPLE_TO_TRACE = 0.4  # vertical sample length / trace spacing (see fault geometry)

SCENARIOS = {
    #             faults  max throw  channels  sheet  noise  fault damage  gas cloud
    "easy":     dict(n_faults=0, throw=(0, 0),   n_channels=4, sheet=True, noise=0.05, damage=0.0, gas=False),
    "faulted":  dict(n_faults=3, throw=(8, 20),  n_channels=4, sheet=True, noise=0.08, damage=0.5, gas=False),
    "pinchout": dict(n_faults=1, throw=(6, 12),  n_channels=2, sheet=True, noise=0.08, damage=0.3, gas=False),
    "noisy":    dict(n_faults=3, throw=(8, 20),  n_channels=4, sheet=True, noise=0.20, damage=0.7, gas=True),
    # HELD-OUT test scenario, calibrated to Parihaka's statistics (realism_check.py): thick, well-resolved,
    # moderately bright reservoir with a regional thickness trend. Never used to tune or select models.
    "parihaka_like": dict(n_faults=2, throw=(8, 20), n_channels=4, sheet=True, noise=0.12, damage=0.4, gas=False,
                          chan_thick=(18, 40), chan_width_scale=3.0, f_hz=35.0, sand_contrast=0.35, trend=1.0, H=20),
}
HELD_OUT = {"parihaka_like", "noisy"}  # scenarios reserved for final testing

# facies: (impedance at top, compaction gradient per sample, porosity mean, porosity sd)
ROCK = {MUD: (6.0, 0.006, 0.08, 0.02), CHAN: (5.4, 0.004, 0.24, 0.03),
        SHEET: (5.6, 0.004, 0.20, 0.03), BASE: (9.0, 0.0, 0.03, 0.01)}


def ricker(f_hz: float, dt_s: float, half: int = 40) -> np.ndarray:
    t = np.arange(-half, half + 1) * dt_s
    a = (np.pi * f_hz * t) ** 2
    return (1 - 2 * a) * np.exp(-a)


def smooth_field(rng, shape, sigma, amp):
    f = ndimage.gaussian_filter(rng.standard_normal(shape), sigma)
    return amp * f / (np.abs(f).max() + 1e-9)


def shift_down(vol: np.ndarray, shift: np.ndarray) -> np.ndarray:
    """Move each column down by `shift` samples (array broadcastable to vol); fill from the top."""
    nz = vol.shape[2]
    k = np.arange(nz)[None, None, :] - np.rint(shift).astype(int)
    return np.take_along_axis(vol, np.clip(k, 0, nz - 1), axis=2)


def build(rng, n_il, n_xl, n_z, p):
    il, xl = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij")
    k = np.arange(n_z)[None, None, :]

    # --- stratigraphy in flat (pre-deformation) coordinates -------------------------------
    facies = np.full((n_il, n_xl, n_z), MUD, np.int8)
    base_top = int(0.82 * n_z)
    facies[:, :, base_top:] = BASE
    chan_top, chan_bot = int(0.40 * n_z), int(0.62 * n_z)  # channel-bearing interval
    # optional regional thickness trend (1 on one side, 0 on the other); deterministic, no extra draws
    trend = np.clip(1 + p.get("trend", 0.0) * 1.5 * (1 - 2 * xl / n_xl), 0, 2) if p.get("trend") else 1.0
    channels = []
    for c in range(p["n_channels"]):
        x0 = rng.uniform(0.1, 0.9) * n_xl
        amp, wl = rng.uniform(5, 18), rng.uniform(40, 120)
        phase, width = rng.uniform(0, 2 * np.pi), rng.uniform(3, 7)
        z_c = rng.uniform(chan_top + 6, chan_bot - 6)
        depth_c = rng.uniform(*p.get("chan_thick", (5, 11)))
        width = width * p.get("chan_width_scale", 1.0)
        centre = x0 + amp * np.sin(2 * np.pi * il / wl + phase) + 0.15 * (il - n_il / 2) * rng.uniform(-1, 1)
        d = np.abs(xl - centre) / width                     # 0 at axis, 1 at bank
        thick = depth_c * np.sqrt(np.clip(1 - d ** 2, 0, None)) * trend  # lens cross-section
        inside = (k >= z_c - thick[..., None] * 0.3) & (k <= z_c + thick[..., None] * 0.7) & (thick[..., None] > 0.5)
        facies[inside & (facies == MUD)] = CHAN
        channels.append(dict(x0=float(x0), amp=float(amp), wavelength=float(wl), width=float(width),
                             z=float(z_c), max_thickness=float(depth_c)))
    sheet = None
    if p["sheet"]:
        # wedge thinning from ~10 samples to 0 along a random azimuth: a stratigraphic pinch-out
        az = rng.uniform(0, 2 * np.pi)
        u = (np.cos(az) * (il - n_il / 2) + np.sin(az) * (xl - n_xl / 2)) / (0.5 * max(n_il, n_xl))
        thick = np.clip(10 * (0.35 - u) / 0.9, 0, 10) * trend  # pinches out ~1/3 of the way across
        z_s = int(0.30 * n_z)
        inside = (k >= z_s) & (k < z_s + thick[..., None])
        facies[inside & (facies == MUD)] = SHEET
        sheet = dict(azimuth_deg=float(np.degrees(az)), top=z_s, max_thickness=10.0,
                     tuning_thickness_samples=2.5)

    porosity = np.empty(facies.shape, np.float32)
    imp = np.empty(facies.shape, np.float32)
    for f, (i0, g, pm, ps) in ROCK.items():
        if f in (CHAN, SHEET) and "sand_contrast" in p:  # weaker sand/mud impedance contrast
            i0 = ROCK[MUD][0] + p["sand_contrast"] * (i0 - ROCK[MUD][0])
        m = facies == f
        porosity[m] = np.clip(pm + ps * rng.standard_normal(m.sum()), 0.0, 0.4)
        imp[m] = i0 + g * np.broadcast_to(k, facies.shape)[m]
    imp *= 1 - 0.8 * (porosity - porosity.mean())  # porosity softens the rock
    # fine, laterally continuous layering (laminations) so faults offset reflectors everywhere,
    # as in real mudstone successions; amplitude varies slowly laterally
    lam = ndimage.gaussian_filter1d(rng.standard_normal(n_z), 1.2)
    lam = (lam / np.abs(lam).max()).astype(np.float32)
    lam_amp = 0.05 * (1 + 0.3 * smooth_field(rng, (n_il, n_xl), 30, 1.0)).astype(np.float32)
    imp *= 1 + lam_amp[..., None] * lam[None, None, :] * (facies != BASE)
    imp *= 1 + 0.02 * rng.standard_normal(imp.shape).astype(np.float32)

    # --- folding (smooth vertical shift) -------------------------------------------------------
    fold = smooth_field(rng, (n_il, n_xl), 25, 8.0) + 0.03 * (il + xl)
    fold -= fold.min()
    facies, porosity, imp = (shift_down(v, fold[..., None]) for v in (facies, porosity, imp))

    # --- normal faults (hanging wall moves down; throw tapers to 0 at the tips) --------------
    block = np.zeros(facies.shape, np.int16)
    zone = np.zeros(facies.shape, bool)
    faults = []
    for fi in range(p["n_faults"]):
        strike = rng.uniform(0, np.pi)
        n_map = np.array([np.cos(strike + np.pi / 2), np.sin(strike + np.pi / 2)])
        c = np.array([rng.uniform(0.25, 0.75) * n_il, rng.uniform(0.25, 0.75) * n_xl])
        dip = np.radians(rng.uniform(55, 75))
        tmax = rng.uniform(*p["throw"])
        half_len = rng.uniform(0.6, 1.4) * max(n_il, n_xl)
        along = (il - c[0]) * np.cos(strike) + (xl - c[1]) * np.sin(strike)
        throw = tmax * np.clip(1 - (along / half_len) ** 2, 0, None)          # elliptical profile
        dist_map = (il - c[0]) * n_map[0] + (xl - c[1]) * n_map[1]            # traces from trace line
        # plane leans with depth. 1 sample (4 ms TWT ~ 5 m at ~2500 m/s) is ~0.4 trace spacings
        # (~12.5 m bins), so the lateral offset per sample is 0.4 / tan(dip) traces.
        signed = dist_map[..., None] - SAMPLE_TO_TRACE * (k - n_z / 2) / np.tan(dip)
        hw = signed > 0
        shift = np.where(hw, throw[..., None], 0.0)
        facies, porosity, imp = (shift_down(v, shift) for v in (facies, porosity, imp))
        block += (hw * (1 << fi)).astype(np.int16)
        zone |= (np.abs(signed) < 1.5) & (throw[..., None] > 0.5)
        faults.append(dict(strike_deg=float(np.degrees(strike)), dip_deg=float(np.degrees(dip)),
                           centre_il_xl=c.tolist(), max_throw_samples=float(tmax), half_length_traces=float(half_len)))

    # --- seismic ---------------------------------------------------------------------------------
    refl = np.diff(np.log(np.maximum(imp, 1e-3)), axis=2, prepend=np.log(np.maximum(imp[..., :1], 1e-3))) / 2
    w = ricker(p.get("f_hz", 25.0), 0.004)
    seis = fftconvolve(refl, w[None, None, :], mode="same").astype(np.float32)
    quality = np.ones((n_il, n_xl), np.float32)
    if p["damage"] > 0 and p["n_faults"] > 0:
        near = ndimage.gaussian_filter(zone.any(axis=2).astype(np.float32), 3)
        quality -= p["damage"] * near / (near.max() + 1e-9)
    if p["gas"]:
        g = np.exp(-(((il - rng.uniform(0.3, 0.7) * n_il) / (0.12 * n_il)) ** 2 +
                     ((xl - rng.uniform(0.3, 0.7) * n_xl) / (0.12 * n_xl)) ** 2))
        quality -= 0.7 * g
    quality = np.clip(quality, 0.15, 1.0)
    # damaged imaging: lose amplitude and lateral coherence, gain noise
    blurred = ndimage.gaussian_filter(seis, (2, 2, 1))
    seis = quality[..., None] * seis + (1 - quality[..., None]) * 0.5 * blurred
    noise = ndimage.gaussian_filter(rng.standard_normal(seis.shape).astype(np.float32), (0.7, 0.7, 1.2))
    seis += (p["noise"] + 0.3 * (1 - quality[..., None])) * seis.std() / noise.std() * noise
    seis = (seis / seis.std() * 400).astype(np.float32)  # Parihaka-like amplitude scale

    meta = dict(classes=CLASSES, channels=channels, sheet=sheet, faults=faults,
                interval_samples=dict(sheet=[int(0.30 * n_z), int(0.30 * n_z) + 10], channels=[chan_top, chan_bot],
                                      basement_top=base_top),
                note="Interval samples are pre-deformation; folding/faulting shift them down by up to "
                     f"{float(fold.max()):.0f} + max throw samples.")
    return facies, porosity, seis, block, zone, quality, meta


def audit_config(base_toml: str, n_z: int, fold_plus_throw: float, H: int = 10) -> str:
    """Copy of phase1.toml retargeted to the synthetic classes and reservoir."""
    out, section = [], None
    for line in base_toml.splitlines():
        s = line.strip()
        if s.startswith("["):
            section = s
        if section == "[parihaka]" and (s.startswith(("class_names", "sand_prone", "mixed", "axis_order", '"', "]", "#"))):
            continue
        if section == "[decision]" and s.startswith("eval_window_samples"):
            line = "eval_window_samples = [0, -1]    # synthetic: whole volume"
        if section == "[decision]" and s.startswith("candidate_spacing_traces"):
            line = "candidate_spacing_traces = 10    # synthetic volumes are smaller than Parihaka"
        if section == "[decision]" and s.startswith("net_thickness_samples"):
            line = f"net_thickness_samples = {H}       # per scenario (thin synthetic channels: 10; parihaka_like: 20)"
        if section == "[holdout]" and s.startswith("buffer_traces"):
            line = "buffer_traces = 8                # scaled to the synthetic block size"
        out.append(line)
        if s == "[parihaka]":
            out += [f"class_names = {json.dumps(CLASSES)}",
                    '# Synthetic truth: both sand types are reservoir',
                    'sand_prone = ["Channel sand", "Sheet sand"]', "mixed = []", 'axis_order = "ilxlz"']
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="synth")
    ap.add_argument("--n", type=int, default=4, help="number of realizations")
    ap.add_argument("--scenario", choices=sorted(SCENARIOS), default="faulted")
    ap.add_argument("--shape", type=int, nargs=3, default=[160, 160, 256], metavar=("IL", "XL", "Z"))
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--config", default=str(Path(__file__).with_name("phase1.toml")))
    a = ap.parse_args()

    base_toml = Path(a.config).read_text() if Path(a.config).exists() else ""
    p = SCENARIOS[a.scenario]
    for r in range(a.n):
        rng = np.random.default_rng([a.seed, r])
        facies, por, seis, block, zone, quality, meta = build(rng, *a.shape, p)
        d = Path(a.out) / f"{a.scenario}_r{r:03d}"
        d.mkdir(parents=True, exist_ok=True)
        np.save(d / "seismic.npy", seis); np.save(d / "labels.npy", facies)
        np.save(d / "porosity.npy", por); np.save(d / "fault_block.npy", block)
        np.save(d / "fault_zone.npy", zone); np.save(d / "imaging_quality.npy", quality)
        meta.update(scenario=a.scenario, params=p, seed=[a.seed, r], shape_il_xl_z=a.shape)
        (d / "meta.json").write_text(json.dumps(meta, indent=2))
        if base_toml:
            (d / "audit.toml").write_text(audit_config(base_toml, a.shape[2], 0, p.get("H", 10)))
        res = np.isin(facies, [CHAN, SHEET])
        print(f"[synth] {d}: reservoir {res.mean():.3%} of voxels, {len(meta['faults'])} faults, "
              f"{len(np.unique(block))} fault compartments, imaging quality min {quality.min():.2f}")


if __name__ == "__main__":
    main()
