#!/usr/bin/env python3
"""Seismic attribute maps over the evaluation window (numpy only, chunked, memory-light).

Maps (il, xl), float32, saved as <out>/<name>.npy:
  rms              RMS amplitude in the window
  envelope_peak_t  time (window sample index) where the smoothed |amplitude| peaks
  bright_samples   samples whose smoothed |amplitude| exceeds the volume's 90th percentile
  bright_center_t  mean window sample index of those bright samples (NaN where there are none)
These are the secondary variables for the seismic-conditioned geostatistical baseline
(Slope Valley is the brightest facies on Parihaka; on the synthetic volumes the sands are soft).

A compressed .npz cannot be memory-mapped, so its array is first streamed to a plain .npy in
--tmp (needs ~1.9 GB free for Parihaka), then read in chunks.

Usage:
  python seismic_attributes.py --seismic data/parihaka_full/parihaka_data_train.npz \
      --window 320 600 --out audit_parihaka_full/attributes --tmp /tmp
"""
import argparse
import shutil
import zipfile
from pathlib import Path

import numpy as np


def open_volume(path: str, tmp: str):
    p = Path(path)
    if p.suffix == ".npz":
        z = zipfile.ZipFile(p)
        members = [m for m in z.namelist() if m.endswith(".npy")]
        if len(members) != 1:
            pick = [m for m in members if Path(m).stem in ("data", "seismic")]
            if len(pick) != 1:
                raise SystemExit(f"{p} holds {members}; cannot tell which is the seismic")
            members = pick
        dst = Path(tmp) / (p.stem + "_" + Path(members[0]).name)
        if not dst.exists():
            print(f"[attr] extracting {members[0]} -> {dst}")
            with z.open(members[0]) as src, open(dst, "wb") as out:
                shutil.copyfileobj(src, out, length=64 << 20)
        return np.load(dst, mmap_mode="r")
    return np.load(p, mmap_mode="r")


def smooth_abs(x, win):
    """Moving average of |x| along the last axis (cumulative-sum filter, numpy only)."""
    a = np.abs(x).astype(np.float32)
    c = np.cumsum(np.pad(a, [(0, 0)] * (a.ndim - 1) + [(win // 2 + 1, win // 2)], mode="edge"), axis=-1)
    return (c[..., win:] - c[..., :-win]) / win


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seismic", required=True)
    ap.add_argument("--window", type=int, nargs=2, required=True, metavar=("Z0", "Z1"))
    ap.add_argument("--axis-order", default="auto", help="auto (longest axis = time) or e.g. zilxl / ilxlz")
    ap.add_argument("--smooth", type=int, default=9, help="samples in the |amplitude| moving average")
    ap.add_argument("--chunk", type=int, default=16)
    ap.add_argument("--tmp", default="/tmp"); ap.add_argument("--out", required=True)
    a = ap.parse_args()

    v = open_volume(a.seismic, a.tmp)
    if a.axis_order == "auto":
        z_ax = int(np.argmax(v.shape)); rest = [i for i in range(3) if i != z_ax]
    else:
        toks, i = [], 0
        while i < len(a.axis_order):
            t = "z" if a.axis_order[i] == "z" else a.axis_order[i:i + 2]; toks.append(t); i += len(t)
        z_ax = toks.index("z"); rest = [toks.index("il"), toks.index("xl")]
    il_ax, xl_ax = rest
    n_il, n_xl = v.shape[il_ax], v.shape[xl_ax]
    z0, z1 = a.window
    print(f"[attr] volume {v.shape}: time axis {z_ax}, inline axis {il_ax} ({n_il}), crossline axis {xl_ax} ({n_xl})")

    def chunk(i0, i1):
        sl = [slice(None)] * 3; sl[il_ax] = slice(i0, i1); sl[z_ax] = slice(z0, z1)
        c = np.asarray(v[tuple(sl)], dtype=np.float32)
        return np.moveaxis(c, (il_ax, xl_ax, z_ax), (0, 1, 2)) if (il_ax, xl_ax, z_ax) != (0, 1, 2) else c

    # pass 1: 90th percentile of smoothed |amplitude| from a sample of inlines
    rng = np.random.default_rng(0)
    sample = np.concatenate([smooth_abs(chunk(i, i + 1), a.smooth).ravel()[::7]
                             for i in sorted(rng.choice(n_il, size=min(40, n_il), replace=False))])
    thr = float(np.percentile(sample, 90))
    out = {k: np.empty((n_il, n_xl), np.float32) for k in ("rms", "envelope_peak_t", "bright_samples", "bright_center_t")}
    t = np.arange(z1 - z0, dtype=np.float32)
    for i0 in range(0, n_il, a.chunk):
        i1 = min(n_il, i0 + a.chunk); c = chunk(i0, i1); e = smooth_abs(c, a.smooth); b = e > thr
        out["rms"][i0:i1] = np.sqrt((c ** 2).mean(-1))
        out["envelope_peak_t"][i0:i1] = e.argmax(-1)
        nb = b.sum(-1); out["bright_samples"][i0:i1] = nb
        with np.errstate(invalid="ignore", divide="ignore"):
            out["bright_center_t"][i0:i1] = np.where(nb > 0, (b * t).sum(-1) / nb, np.nan)
        if (i0 // a.chunk) % 10 == 0:
            print(f"[attr] inlines {i0}-{i1} of {n_il}")
    Path(a.out).mkdir(parents=True, exist_ok=True)
    for k, m in out.items():
        np.save(Path(a.out) / f"{k}.npy", m)
    (Path(a.out) / "README.txt").write_text(
        f"Attribute maps from {a.seismic}, window samples [{z0}, {z1}), smoothing {a.smooth}, "
        f"bright threshold (p90 of smoothed |amp|) {thr:.4g}. Times are window sample indices.\n")
    print(f"[attr] done -> {a.out}")


if __name__ == "__main__":
    main()
