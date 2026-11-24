#!/usr/bin/env python3
"""Small synthetic stand-ins for the real data, used only to test the audit code.

Parihaka-like: layered facies, channels, an MTD, a normal fault that offsets everything,
seismic = impedance reflectivity convolved with a Ricker wavelet + noise. Labels 1..6,
stored (z, il, xl) to exercise axis detection.
Volve-like: three LAS wells with GR/RHOB/PHIF/VSH/TVD and a tops CSV.
"""
import sys
from pathlib import Path

import numpy as np

out = Path(sys.argv[1] if len(sys.argv) > 1 else "synthetic")
out.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(0)
n_il, n_xl, n_z = 96, 80, 160

z = np.arange(n_z)[None, None, :]
lab = np.full((n_il, n_xl, n_z), 2, np.int8)               # Slope Mudstone A
lab[..., 120:] = 1                                           # Basement/Other
lab[..., 70:100] = 4                                         # Slope Mudstone B
il, xl = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij")
for c0, w in ((20, 5), (55, 4)):                             # sinuous channels (Slope Valley)
    centre = c0 + 6 * np.sin(il / 9.0)
    m = (np.abs(xl - centre) < w)[..., None] & (z >= 78) & (z < 92)
    lab[m] = 5
canyon = (np.hypot(il - 70, xl - 40) < 10)[..., None] & (z >= 40) & (z < 60)
lab[canyon] = 6                                              # Submarine Canyon System
mtd = (il < 30)[..., None] & (z >= 30) & (z < 45)
lab[mtd] = 3                                                 # MTD
throw = 12                                                   # normal fault at xl ~ 0.6*il + 30
hw = xl > 0.6 * il + 30
lab[hw] = np.roll(lab[hw], throw, axis=-1)

imp = np.choose(lab - 1, [9.0, 6.0, 6.5, 7.0, 7.8, 8.2]).astype(np.float32)
imp += rng.normal(0, 0.15, imp.shape).astype(np.float32)
refl = np.diff(np.log(imp), axis=-1, prepend=np.log(imp[..., :1]))
t = np.arange(-15, 16) * 0.004; f = 30.0
ricker = (1 - 2 * (np.pi * f * t) ** 2) * np.exp(-(np.pi * f * t) ** 2)
from scipy.signal import fftconvolve
seis = fftconvolve(refl, ricker[None, None, :], mode="same").astype(np.float32)
seis += rng.normal(0, 0.02 * seis.std(), seis.shape).astype(np.float32)
np.save(out / "seismic.npy", np.transpose(seis, (2, 0, 1)))  # (z, il, xl)
np.save(out / "labels.npy", np.transpose(lab, (2, 0, 1)))
print("synthetic parihaka:", seis.shape)

las_dir = out / "volve_las"; las_dir.mkdir(exist_ok=True)
tops = ["Well,Surface,MD"]
for k, name in enumerate(["NO 15/9-F-1", "NO 15/9-F-11 B", "NO 15/9-F-4"]):
    md = np.arange(2600.0, 3300.0, 0.5)
    top, base = 2800 + 30 * k, 2900 + 30 * k
    inres = (md >= top) & (md <= base)
    gr = np.where(inres, 40, 110) + rng.normal(0, 8, md.size)
    vsh = np.clip((gr - 30) / 90, 0, 1)
    phi = np.where(inres, 0.24, 0.06) + rng.normal(0, 0.02, md.size)
    rhob = 2.65 - 1.65 * phi
    tvd = 2600 + (md - 2600) * (0.95 - 0.1 * k)
    gr[:40] = np.nan
    curves = [("DEPT", "M", md), ("GR", "GAPI", gr), ("RHOB", "G/C3", rhob), ("TVD", "M", tvd)]
    if k != 2:                                               # third well lacks a CPI
        curves += [("PHIF", "V/V", phi), ("VSH", "V/V", vsh)]
    lines = ["~VERSION INFORMATION", " VERS.   2.0 :", " WRAP.   NO  :", "~WELL INFORMATION",
             f" STRT.M {md[0]:.1f} :", f" STOP.M {md[-1]:.1f} :", " STEP.M 0.5 :", " NULL.  -999.25 :",
             f" WELL.  {name} : WELL", "~CURVE INFORMATION"]
    lines += [f" {m}.{u} : {m}" for m, u, _ in curves]
    lines.append("~A " + " ".join(m for m, _, _ in curves))
    arr = np.column_stack([np.nan_to_num(c, nan=-999.25) for _, _, c in curves])
    lines += [" ".join(f"{v:.4f}" for v in row) for row in arr]
    (las_dir / f"{name.replace(' ', '_').replace('/', '_')}.las").write_text("\n".join(lines))
    tops += [f"{name},Hugin Fm. Top,{top}", f"{name},Hugin Fm. Base,{base}"]
(las_dir / "readme.pdf").write_bytes(b"%PDF-1.4 placeholder")
(las_dir / "broken.las").write_text("~A not a las file\n1 2 3")
(out / "tops.csv").write_text("\n".join(tops))
print("synthetic volve:", las_dir)
