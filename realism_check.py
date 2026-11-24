#!/usr/bin/env python3
"""Synthetic-vs-real gap check: the same statistics on any volume (numpy only, chunked).

Run it on Parihaka and on synthetic realizations and compare the JSON/markdown side by side.
Statistics (inside the evaluation window):
  reservoir_fraction              share of voxels that are reservoir
  traces_with_reservoir           share of traces with any reservoir
  thickness_p10/p50/p90           reservoir samples per trace, where present
  base_rate_H                     share of traces with >= H reservoir samples (no connectivity)
  dominant_freq_hz                peak of the mean amplitude spectrum (4 ms sampling)
  reservoir_rms_contrast          RMS amplitude in reservoir / RMS elsewhere
  lineament_p90_fraction_in_res   share of reservoir traces on high-lineament traces (needs --lineament)
  lateral_corr_len_traces         distance at which reservoir-thickness autocorrelation falls below 1/e

Usage:
  python realism_check.py --seismic S --labels L --reservoir-codes 5 --window 320 600 --H 20 \
      [--lineament lineament_map.npy] [--tmp /tmp] --name parihaka --out realism/parihaka.json
"""
import argparse
import json
from pathlib import Path

import numpy as np

from seismic_attributes import open_volume


def to_ilxlz(v, order):
    if order == "auto":
        z = int(np.argmax(v.shape)); r = [i for i in range(3) if i != z]; perm = (r[0], r[1], z)
    else:
        toks, i = [], 0
        while i < len(order):
            t = "z" if order[i] == "z" else order[i:i + 2]; toks.append(t); i += len(t)
        perm = (toks.index("il"), toks.index("xl"), toks.index("z"))
    return perm


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seismic", required=True); ap.add_argument("--labels", required=True)
    ap.add_argument("--reservoir-codes", type=int, nargs="+", required=True)
    ap.add_argument("--window", type=int, nargs=2, required=True); ap.add_argument("--H", type=int, required=True)
    ap.add_argument("--axis-order", default="auto"); ap.add_argument("--lineament")
    ap.add_argument("--dt", type=float, default=0.004); ap.add_argument("--tmp", default="/tmp")
    ap.add_argument("--name", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--attributes", help="seismic_attributes.py output dir: adds how well each attribute tracks "
                    "true reservoir thickness, overall and locally (after removing block means ~11%% of the width)")
    a = ap.parse_args()
    S = open_volume(a.seismic, a.tmp); L = open_volume(a.labels, a.tmp)
    ps, pl = to_ilxlz(S, a.axis_order), to_ilxlz(L, a.axis_order)
    n_il = S.shape[ps[0]]; z0, z1 = a.window
    codes = np.array(a.reservoir_codes)

    def chunk(V, perm, i0, i1):
        sl = [slice(None)] * 3; sl[perm[0]] = slice(i0, i1); sl[perm[2]] = slice(z0, z1)
        return np.transpose(np.asarray(V[tuple(sl)]), perm)

    thick = []; n_res = n_tot = 0; ss_res = ss_oth = 0.0; c_res = c_oth = 0; spec = None
    for i0 in range(0, n_il, 16):
        i1 = min(n_il, i0 + 16)
        s = chunk(S, ps, i0, i1).astype(np.float32); r = np.isin(chunk(L, pl, i0, i1), codes)
        thick.append(r.sum(-1)); n_res += r.sum(); n_tot += r.size
        ss_res += float((s[r] ** 2).sum()); c_res += int(r.sum()); ss_oth += float((s[~r] ** 2).sum()); c_oth += int((~r).sum())
        sp = np.abs(np.fft.rfft(s[::4, ::4] - s[::4, ::4].mean(-1, keepdims=True), axis=-1)).mean((0, 1))
        spec = sp if spec is None else spec + sp
    thick = np.concatenate(thick).astype(np.float32)
    freqs = np.fft.rfftfreq(z1 - z0, a.dt)
    present = thick[thick > 0]
    # lateral correlation length of the thickness map (along both axes, averaged)
    tm = thick - thick.mean(); lag_len = []
    for ax in (0, 1):
        n = tm.shape[ax]; var = (tm ** 2).mean(); L_ = n
        for lag in range(1, n // 2):
            x = np.take(tm, range(0, n - lag), axis=ax); y = np.take(tm, range(lag, n), axis=ax)
            if (x * y).mean() / var < np.exp(-1):
                L_ = lag; break
        lag_len.append(L_)
    out = {"name": a.name, "shape_il_xl": list(thick.shape), "window": [z0, z1], "H": a.H,
           "reservoir_fraction": float(n_res / n_tot), "traces_with_reservoir": float((thick > 0).mean()),
           "thickness_p10_p50_p90": [float(x) for x in np.percentile(present, [10, 50, 90])] if present.size else None,
           "base_rate_H": float((thick >= a.H).mean()),
           "base_rate_H_among_traces_with_reservoir": float((present >= a.H).mean()) if present.size else None,
           "dominant_freq_hz": float(freqs[1:][np.argmax(spec[1:])]),
           "reservoir_rms_contrast": float(np.sqrt(ss_res / max(c_res, 1)) / np.sqrt(ss_oth / max(c_oth, 1))),
           "lateral_corr_len_traces": [int(x) for x in lag_len],
           "lateral_corr_len_fraction_of_width": [round(lag_len[0] / thick.shape[0], 3), round(lag_len[1] / thick.shape[1], 3)]}
    if a.lineament:
        lin = np.load(a.lineament); hi = lin > np.percentile(lin, 90)
        out["lineament_p90_fraction_in_res"] = float(hi[thick > 0].mean())
    if a.attributes:
        B = max(4, round(0.11 * thick.shape[1]))   # Parihaka: 64 of 590 traces
        def detrend(z):
            z = z.astype(float).copy()
            for i in range(0, z.shape[0], B):
                for j in range(0, z.shape[1], B):
                    z[i:i + B, j:j + B] -= np.nanmean(z[i:i + B, j:j + B])
            return z
        out["attribute_vs_thickness_r"] = {}
        for f in sorted(Path(a.attributes).glob("*.npy")):
            x = np.load(f).astype(float)
            if x.shape != thick.shape: continue
            m = np.isfinite(x); xd, td = detrend(np.where(m, x, np.nan)), detrend(thick.astype(float))
            mm = np.isfinite(xd)
            out["attribute_vs_thickness_r"][f.stem] = {
                "overall": round(float(np.corrcoef(x[m], thick[m])[0, 1]), 3),
                "local": round(float(np.corrcoef(xd[mm], td[mm])[0, 1]), 3)}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(out, indent=2))
    print(json.dumps(out))


if __name__ == "__main__":
    main()
