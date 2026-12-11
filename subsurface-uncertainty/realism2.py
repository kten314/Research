#!/usr/bin/env python3
"""Realism statistics that need no labels beyond the available wells (REGISTRY #17 realism gate).

Seismic statistics use the whole survey's seismic in the evaluation window; target statistics use
only well columns (on the real surveys: the 40-well sets, which lie outside their test folds).
The same function runs on synthetic surveys with randomly placed wells, so the two are comparable.

Statistics
  seismic: spectral centroid and 95%-power frequency (Hz), power share below 8 Hz, amplitude excess kurtosis,
           mean lateral trace correlation at lags 1 and 8, share of neighbouring-trace pairs with
           correlation < 0.6 (discontinuity density), CV of the trace-RMS map, RMS-map correlation length
  wells:   share of wells with target, target thickness p10/p50/p90 (samples), separate target
           intervals per well, relative depth of the target centre, and how well amplitude tracks
           thickness at the wells (r of thickness with trace RMS and with bright-sample count)

Usage (real survey):
  python realism2.py --seismic S --labels L --config CFG --wells W1.npz W2.npz ... --name parihaka --out x.json
"""
from __future__ import annotations

import argparse
import json
import tomllib
from pathlib import Path

import numpy as np


def seismic_stats(s: np.ndarray, dt: float = 0.004, step: int = 4) -> dict:
    s = s.astype(np.float32)
    sub = s[::step, ::step]
    sub = sub - sub.mean(-1, keepdims=True)
    pw = (np.abs(np.fft.rfft(sub, axis=-1)) ** 2).mean((0, 1))
    f = np.fft.rfftfreq(s.shape[-1], dt)
    cpw = np.cumsum(pw) / pw.sum()
    a = s[::2, ::2].ravel()
    a = (a - a.mean()) / (a.std() + 1e-9)

    def lag_corr(lag):
        out = []
        for ax in (0, 1):
            x = np.take(s, range(0, s.shape[ax] - lag, step), axis=ax)
            y = np.take(s, range(lag, s.shape[ax], step), axis=ax)
            x = x - x.mean(-1, keepdims=True); y = y - y.mean(-1, keepdims=True)
            r = (x * y).sum(-1) / np.sqrt((x * x).sum(-1) * (y * y).sum(-1) + 1e-12)
            out.append(r.ravel())
        return np.concatenate(out)

    r1, r8 = lag_corr(1), lag_corr(8)
    rms = np.sqrt((s ** 2).mean(-1))
    rm = rms - rms.mean(); var = (rm ** 2).mean(); L = []
    for ax in (0, 1):
        n = rm.shape[ax]; Lx = n
        for lag in range(1, n // 2):
            x = np.take(rm, range(0, n - lag), axis=ax); y = np.take(rm, range(lag, n), axis=ax)
            if (x * y).mean() / var < np.exp(-1):
                Lx = lag; break
        L.append(Lx)
    return {"spec_centroid_hz": float((f * pw).sum() / pw.sum()), "f95_hz": float(f[np.searchsorted(cpw, 0.95)]),
            "low_freq_power_share_lt8hz": float(pw[f < 8].sum() / pw.sum()),
            "amp_excess_kurtosis": float((a ** 4).mean() - 3), "lat_corr_lag1": float(np.median(r1)),
            "lat_corr_lag8": float(np.median(r8)), "discontinuity_share": float((r1 < 0.6).mean()),
            "rms_cv": float(rms.std() / rms.mean()), "rms_corr_len_traces": float(np.mean(L)),
            "rms_corr_len_frac_width": float(np.mean([L[0] / rms.shape[0], L[1] / rms.shape[1]]))}


def well_stats(s: np.ndarray, il: np.ndarray, xl: np.ndarray, tgt: np.ndarray) -> dict:
    """tgt: (n_wells, nz) bool target columns inside the window."""
    th = tgt.sum(1).astype(float); has = th > 0
    thr = np.percentile(np.abs(s[::4, ::4]), 90)
    col = s[il, xl].astype(np.float32)
    rms = np.sqrt((col ** 2).mean(1)); bright = (np.abs(col) > thr).sum(1)
    n_int = np.array([np.count_nonzero(np.diff(np.r_[0, t.astype(int), 0]) == 1) for t in tgt])
    nz = tgt.shape[1]
    cen = np.array([np.nonzero(t)[0].mean() / nz for t in tgt[has]]) if has.any() else np.array([np.nan])
    r = lambda x: float(np.corrcoef(x, th)[0, 1]) if th.std() > 0 and x.std() > 0 else float("nan")
    p = np.percentile(th[has], [10, 50, 90]) if has.any() else [np.nan] * 3
    return {"n_wells": int(len(th)), "share_wells_with_target": float(has.mean()),
            "thick_p10": float(p[0]), "thick_p50": float(p[1]), "thick_p90": float(p[2]),
            "thick_p50_rel_window": float(p[1] / nz), "intervals_per_well": float(n_int[has].mean()) if has.any() else 0.0,
            "centre_rel_depth": float(np.nanmean(cen)), "r_thick_rms": r(rms), "r_thick_bright": r(bright.astype(float))}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seismic", required=True); ap.add_argument("--labels", required=True, help="only used to read the label coding (0/1-based)")
    ap.add_argument("--config", required=True); ap.add_argument("--wells", nargs="+", required=True)
    ap.add_argument("--name", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--seismic-window", action="store_true", help="--seismic is already the (il, xl, window) crop")
    a = ap.parse_args()
    import sys; sys.path.insert(0, str(Path(__file__).parent))
    from parihaka_audit import load_array, to_il_xl_z
    from scoring import reservoir_lut
    cfg = tomllib.loads(Path(a.config).read_text()); order = cfg["parihaka"]["axis_order"]
    z0, z1 = cfg["decision"]["eval_window_samples"]
    if a.seismic_window:
        s = np.array(np.load(a.seismic, mmap_mode="r"), np.float32); z1 = z0 + s.shape[2] if z1 == -1 else z1
        assert s.shape[2] == z1 - z0, (s.shape, z0, z1)
    else:
        S = to_il_xl_z(load_array(a.seismic), order, [])
        z1 = S.shape[2] if z1 == -1 else z1
        s = np.array(S[:, :, z0:z1], np.float32); del S
    lab = to_il_xl_z(load_array(a.labels), order, [])
    lut = reservoir_lut(cfg, lab[::8, ::8, z0:z1]); del lab
    il, xl, tg = [], [], []
    for w in a.wells:
        W = np.load(w); il.append(W["il"]); xl.append(W["xl"]); tg.append(lut[W["facies"][:, z0:z1].astype(np.int64)])
    il, xl, tg = np.concatenate(il), np.concatenate(xl), np.concatenate(tg)
    _, u = np.unique(il * 100000 + xl, return_index=True)
    out = {"name": a.name, "shape": list(s.shape), **seismic_stats(s), **well_stats(s, il[u], xl[u], tg[u])}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.out).write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
