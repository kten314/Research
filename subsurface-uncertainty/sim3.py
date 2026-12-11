#!/usr/bin/env python3
"""Simulator v3 (REGISTRY #19): synthetic surveys built from real ingredients, labelled by the benchmark rule.

  pure     vertical stacking + impedance from real Volve logs (time domain, 4 ms), lateral variation by smooth random
           fields, folds/faults; reflectivity convolved with a wavelet estimated from a real survey; real noise added.
  planted  a crop of real seismic (F3 or Parihaka) with synthetic bodies added through that survey's wavelet.
Both carry 3 look-alike candidate units; one, chosen at random, is the target (15%: invisible, |contrast| < 1%).
Labels: per trace, target samples in connected bodies with footprint >= A (count >= H = success), net count, centre.

  python sim3.py prep   --out /tmp/sim3                       # Volve columns, wavelets
  python sim3.py build  --out /tmp/sim3 --kind pure --n 200 --seed 1 [--start 0]
"""
import argparse, glob, json, warnings
from pathlib import Path
import numpy as np
from scipy import ndimage, signal

N, Z, M = 128, 256, 64          # lateral size, samples, vertical margin for structure shifts
H, A = 20, 25                   # benchmark success rule
SURVEYS = {"f3": ("/tmp/f3/f3_seismic.npy", 0, 255),
           "parihaka": ("/mnt/user-data/uploads/phase1/data/parihaka_full/window_320_600_f16.npy", 0, 280)}
VOLVE = "/tmp/volve/volve"
# pure-synthetic knobs (tunable only on the label-free coverage check; changes logged in REGISTRY #19)
PURE = dict(fold_max=25.0, dip=0.15, faults=(0, 0, 1, 2, 3), sig_max=0.5, eta_max=0.05, snr=(2.0, 15.0), stretch=(0.6, 1.5), noise="real", quant=0.03, lz_scale=1.0, join_sd=0.03, lat_sigma=(5.0, 40.0), zone_sd=0.0)
# frozen 2026-11-30 after the label-free coverage check (logged in REGISTRY #19): coherent, gently deformed, moderately zoned
PURE.update(fold_max=3.0, dip=0.03, faults=(0, 0, 0, 1), sig_max=0.15, eta_max=0.01, snr=(10.0, 60.0), lat_sigma=(30.0, 100.0), zone_sd=0.3, join_sd=0.01)


# ------------------------------------------------------------------ real ingredients
def volve_columns():
    """Continuous stretches of (impedance, sand) in two-way time at 4 ms, from wells with DT + RHOB + GR."""
    import lasio
    warnings.filterwarnings("ignore")
    cols = []
    for f in sorted(glob.glob(f"{VOLVE}/**/*INPUT*.LAS", recursive=True)):
        L = lasio.read(f); names = [c.mnemonic for c in L.curves]
        if not all(k in names for k in ("DT", "RHOB", "GR")):
            continue
        d = L.index.astype(float); dt, rho, gr = (np.asarray(L[k], float) for k in ("DT", "RHOB", "GR"))
        ok = np.isfinite(dt) & np.isfinite(rho) & np.isfinite(gr) & (dt > 40) & (dt < 200) & (rho > 1.5) & (rho < 3.2)
        g0, g1 = np.nanpercentile(gr[ok], [5, 95]); vsh = np.clip((gr - g0) / (g1 - g0), 0, 1)
        lab, n = ndimage.label(ok)
        for k in range(1, n + 1):
            idx = np.nonzero(lab == k)[0]
            if idx.size < 200:
                continue
            dz = np.diff(d[idx], prepend=d[idx[0]]); twt = np.cumsum(2 * dz * dt[idx] * 1e-6 / 0.3048)
            b = (twt / 0.004).astype(int)
            imp = rho[idx] * 0.3048 / (dt[idx] * 1e-6)
            nb = b.max() + 1; cnt = np.bincount(b, minlength=nb)
            good = cnt > 0
            imp_t = np.bincount(b, imp, nb)[good] / cnt[good]; sand_t = (np.bincount(b, vsh[idx] < 0.5, nb)[good] / cnt[good]) > 0.5
            if imp_t.size >= 60:
                cols.append((Path(f).parent.name, imp_t.astype(np.float32), sand_t))
    return cols


def survey(name):
    p, z0, z1 = SURVEYS[name]
    return np.load(p, mmap_mode="r"), z0, z1


def estimate_wavelet(name, n_tr=4000, half=40, seed=0):
    """Zero-phase wavelet from the average amplitude spectrum of random traces (statistical method)."""
    v, z0, z1 = survey(name); rng = np.random.default_rng(seed)
    i = rng.integers(0, v.shape[0], n_tr); j = rng.integers(0, v.shape[1], n_tr)
    tr = np.asarray(v[i, j, z0:z1], np.float32); tr = (tr - tr.mean(1, keepdims=True)) * np.hanning(tr.shape[1])
    amp = np.sqrt((np.abs(np.fft.rfft(tr, n=512, axis=1)) ** 2).mean(0))
    amp = ndimage.uniform_filter1d(amp, 5)
    w = np.fft.fftshift(np.fft.irfft(amp, n=512))[256 - half:256 + half + 1] * np.hanning(2 * half + 1)
    return (w / np.abs(w).max()).astype(np.float32)


def real_crop(rng, name, nx=N, ny=N):
    """(nx, ny, Z) float32 crop of a real survey; F3 (255 samples) padded by one sample, Parihaka cut to Z."""
    v, z0, z1 = survey(name)
    i = rng.integers(0, v.shape[0] - nx); j = rng.integers(0, v.shape[1] - ny)
    c = np.asarray(v[i:i + nx, j:j + ny, z0:z1], np.float32)
    if c.shape[2] < Z:
        c = np.pad(c, ((0, 0), (0, 0), (0, Z - c.shape[2])))
    else:
        o = rng.integers(0, c.shape[2] - Z + 1); c = c[:, :, o:o + Z]
    return c


def real_noise(rng, name):
    """Noise from a real survey: adjacent-trace differences / sqrt 2 (noise + small geology), random crop."""
    c = real_crop(rng, name, N + 1, N)
    return (c[1:] - c[:-1]) / np.sqrt(2)


# ------------------------------------------------------------------ helpers
def smooth(rng, shape, sigma):
    f = ndimage.gaussian_filter(rng.standard_normal(shape), sigma, mode="wrap"); f -= f.mean()
    return f / (f.std() + 1e-9)


def shift_down(vol, shift):
    k = np.arange(vol.shape[2])[None, None, :] - np.rint(shift).astype(np.int32)[..., None]
    return np.take_along_axis(vol, np.clip(k, 0, vol.shape[2] - 1), axis=2)


def p95(x):
    return float(np.percentile(np.abs(x), 95)) + 1e-9


def rotate_stretch(rng, w):
    """random phase rotation (+-30 deg) and stretch (0.8-1.25) of a wavelet."""
    ph = np.deg2rad(rng.uniform(-30, 30)); w = np.cos(ph) * w - np.sin(ph) * np.imag(signal.hilbert(w))
    s = rng.uniform(0.8, 1.25); t = np.arange(len(w)) - len(w) // 2
    w = np.interp(t / s, t, w); return (w / np.abs(w).max()).astype(np.float32)


def body_thickness(rng):
    """Map (N, N) of body thickness in samples: random-field patch, sinuous channel(s), lobe(s) or sheet with a pinch-out."""
    tmax = rng.uniform(10, 60); kind = rng.choice(["patch", "channel", "lobe", "sheet"])
    y, x = np.mgrid[0:N, 0:N].astype(float)
    if rng.random() < 0.5:
        x, y = y, x
    if kind == "patch":
        f = smooth(rng, (N, N), rng.uniform(6, 25)); thr = rng.uniform(-0.3, 1.0)
        t = np.clip((f - thr) / (f.max() - thr + 1e-9), 0, 1)
    elif kind == "channel":
        t = np.zeros((N, N))
        for _ in range(rng.integers(1, 4)):
            c = rng.uniform(10, N - 10) + rng.uniform(5, 30) * np.sin(2 * np.pi * x / rng.uniform(40, 200) + rng.uniform(0, 6.3))
            c = c + np.cumsum(rng.normal(0, 0.8, N))[None, :].repeat(N, 0) * (x > -1)
            w = rng.uniform(4, 20); t = np.maximum(t, np.sqrt(np.clip(1 - ((y - c) / w) ** 2, 0, None)))
    elif kind == "lobe":
        t = np.zeros((N, N))
        for _ in range(rng.integers(1, 4)):
            cx, cy, a, b, th = rng.uniform(0, N), rng.uniform(0, N), rng.uniform(10, 50), rng.uniform(8, 35), rng.uniform(0, np.pi)
            u = ((x - cx) * np.cos(th) + (y - cy) * np.sin(th)) / a; v = (-(x - cx) * np.sin(th) + (y - cy) * np.cos(th)) / b
            t = np.maximum(t, np.sqrt(np.clip(1 - u ** 2 - v ** 2, 0, None)))
    else:
        edge = smooth(rng, (N, N), 30) * 0.3 + (x / N - rng.uniform(0.2, 0.8)) * rng.choice([-1, 1]) * 3
        t = np.clip(edge, 0, 1) ** 0.5 * (1 + 0.3 * smooth(rng, (N, N), 15)).clip(0.4, None)
    return tmax * np.clip(t, 0, None) / max(np.clip(t, 0, None).max(), 1e-9)


def candidate_units(rng, z_lo, z_hi):
    """3 look-alike candidate bodies: (top map, thickness map, log-impedance contrast); one random target index."""
    units, tops = [], np.sort(rng.choice(np.arange(z_lo, z_hi, 6), 3, replace=False))
    for z in tops:
        T = body_thickness(rng)
        top = z + 4 * smooth(rng, (N, N), 40) + rng.uniform(-0.1, 0.1) * (np.arange(N)[:, None] - N / 2)
        c = rng.choice([-1, 1]) * rng.uniform(0.06, 0.30)
        units.append([top, T, np.log1p(c)])
    tgt = int(rng.integers(3)); invisible = bool(rng.random() < 0.15)
    if invisible:
        units[tgt][2] = np.log1p(rng.uniform(-0.01, 0.01))
    return units, tgt, invisible


def body_mask(top, T, nz):
    k = np.arange(nz)[None, None, :]
    return (k >= top[..., None]) & (k < (top + T)[..., None])


def labels(target):
    cnt = connected_success(target)
    net = target.sum(2); zz = np.arange(target.shape[2])[None, None, :]
    cen = np.where(net > 0, (target * zz).sum(2) / np.maximum(net, 1), -1)
    return {"success": cnt >= H, "count": cnt.astype(np.int16), "net": net.astype(np.int16), "centre": cen.astype(np.float32)}


def connected_success(t):
    lab, n = ndimage.label(t, structure=ndimage.generate_binary_structure(3, 1))
    if n == 0:
        return np.zeros(t.shape[:2], int)
    nz = np.nonzero(lab); col = nz[0].astype(np.int64) * t.shape[1] + nz[1]
    keys = np.unique(lab[nz].astype(np.int64) * (t.shape[0] * t.shape[1]) + col)
    fp = np.bincount(keys // (t.shape[0] * t.shape[1]), minlength=n + 1); ok = fp >= A; ok[0] = False
    return ok[lab].sum(2)


# ------------------------------------------------------------------ builders
def build_pure(rng, cols, wavelets):
    Zw = Z + 2 * M
    s = rng.uniform(*PURE["stretch"]); L = int(Zw / s) + 2
    li_parts, sd_parts, last = [], [], None          # block bootstrap of real log segments (40-120 samples), levels matched at joins
    while sum(p.size for p in li_parts) < L:
        _, imp_c, sand_c = cols[rng.integers(len(cols))]
        n = int(min(rng.integers(40, 121), imp_c.size)); o = rng.integers(0, imp_c.size - n + 1)
        seg = np.log(imp_c[o:o + n]).astype(float)
        if last is not None:
            seg = seg - seg[0] + last + rng.normal(0, PURE["join_sd"])
        li_parts.append(seg); sd_parts.append(sand_c[o:o + n]); last = seg[-1]
    li_c, sand_c = np.concatenate(li_parts)[:L], np.concatenate(sd_parts)[:L]
    t = np.linspace(0, L - 1, Zw)
    li = ndimage.median_filter(np.interp(t, np.arange(L), li_c), 3); sand = sand_c[np.rint(t).astype(int)]
    li = li.mean() + PURE["lz_scale"] * (li - li.mean())
    if PURE["zone_sd"] > 0:                                   # depth zonation: quiet vs strongly layered intervals
        gain = np.exp(PURE["zone_sd"] * ndimage.gaussian_filter1d(rng.standard_normal(Zw), rng.uniform(15, 40)) * np.sqrt(30))
        base = ndimage.uniform_filter1d(li, 31); li = base + gain * (li - base)
    q = np.rint(li / PURE["quant"]).astype(int) * 2 + sand                                    # blocky beds: impedance step or facies change
    starts = np.r_[0, np.nonzero(np.diff(q))[0] + 1]; starts = starts[np.r_[True, np.diff(starts) >= 2]]
    th0 = np.diff(np.r_[starts, Zw]).astype(float); lz = np.array([li[a:b].mean() for a, b in zip(starts, np.r_[starts[1:], Zw])])
    nb = len(starts); G0 = smooth(rng, (N, N), rng.uniform(8, 60)); rho, sig, eta = rng.uniform(0.3, 0.9), rng.uniform(0.05, PURE["sig_max"]), rng.uniform(0, PURE["eta_max"])
    thick = np.empty((N, N, nb), np.float32); limp = np.empty((N, N, nb), np.float32)
    for k in range(nb):
        g = rho * G0 + np.sqrt(1 - rho ** 2) * smooth(rng, (N, N), rng.uniform(*PURE["lat_sigma"]))
        thick[..., k] = th0[k] * np.exp(sig * g); limp[..., k] = lz[k] + eta * smooth(rng, (N, N), rng.uniform(*PURE["lat_sigma"]))
    tops = np.cumsum(thick, 2) - thick
    idx = np.zeros((N, N, Zw), np.int16); zz = np.arange(Zw, dtype=np.float32)
    for k in range(1, nb):
        idx += (zz[None, None, :] >= tops[..., k:k + 1])
    lz_vol = np.take_along_axis(limp, idx.astype(np.int64), 2)
    units, tgt, invisible = candidate_units(rng, M + 10, M + Z - 70)
    target = None
    for u, (top, T, dc) in enumerate(units):
        m = body_mask(top, T, Zw); lz_vol = lz_vol + m * dc
        if u == tgt:
            target = m
    shift = rng.uniform(0, PURE["fold_max"]) * smooth(rng, (N, N), rng.uniform(20, 80)) + rng.uniform(-1, 1) * PURE["dip"] * (np.arange(N)[:, None] - N / 2) \
        + rng.uniform(-1, 1) * PURE["dip"] * (np.arange(N)[None, :] - N / 2)
    for _ in range(rng.choice(PURE["faults"])):
        a, b = rng.uniform(0, np.pi), rng.uniform(0, N); y, x = np.mgrid[0:N, 0:N]
        shift = shift + rng.uniform(3, 25) * rng.choice([-1, 1]) * ((x * np.cos(a) + y * np.sin(a)) > b)
    lz_vol = shift_down(lz_vol, shift); target = shift_down(target, shift)
    refl = np.diff(lz_vol, axis=2, append=lz_vol[..., -1:]) / 2
    wname = str(rng.choice(list(wavelets))); w = rotate_stretch(rng, wavelets[wname])
    seis = ndimage.convolve1d(refl, w, axis=2)[:, :, M:M + Z]; target = target[:, :, M:M + Z]
    snr = rng.uniform(*PURE["snr"]); nname = str(rng.choice(list(SURVEYS)))
    noise = real_noise(rng, nname) if PURE["noise"] == "real" else ndimage.gaussian_filter(rng.standard_normal((N, N, Z)), (1, 1, 0.7))
    seis = seis / p95(seis) + noise / p95(noise) / snr
    return seis.astype(np.float32), labels(target), {"kind": "pure", "wavelet": wname, "noise": nname, "snr": snr, "target": tgt,
                                                     "invisible": invisible, "n_beds": nb, "contrast": float(np.expm1(units[tgt][2]))}


def build_planted(rng, wavelets):
    name = str(rng.choice(list(SURVEYS))); seis = real_crop(rng, name)
    units, tgt, invisible = candidate_units(rng, 8, Z - 70)
    lz = np.zeros(seis.shape, np.float32); target = None
    for u, (top, T, dc) in enumerate(units):
        m = body_mask(top, T, Z); lz += m * dc
        if u == tgt:
            target = m
    refl = np.diff(lz, axis=2, append=lz[..., -1:]) / 2
    k = p95(seis) / 0.08                                         # assume the strongest reflectors ~ 0.08 reflection coefficient
    seis = seis + k * ndimage.convolve1d(refl, wavelets[name], axis=2)
    return seis.astype(np.float32), labels(target), {"kind": "planted", "survey": name, "target": tgt, "invisible": invisible,
                                                     "contrast": float(np.expm1(units[tgt][2]))}


# ------------------------------------------------------------------ CLI
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["prep", "build"]); ap.add_argument("--out", required=True)
    ap.add_argument("--kind", choices=["pure", "planted", "crop"]); ap.add_argument("--n", type=int, default=1)
    ap.add_argument("--seed", type=int, default=0); ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--save-seismic", action="store_true", help="keep the seismic volume (smoke tests only)")
    a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    if a.cmd == "prep":
        cols = volve_columns(); wav = {n: estimate_wavelet(n) for n in SURVEYS}
        np.savez(out / "ingredients.npz", **{f"col{k}_imp": c[1] for k, c in enumerate(cols)}, **{f"col{k}_sand": c[2] for k, c in enumerate(cols)},
                 **{f"wav_{n}": w for n, w in wav.items()})
        print(json.dumps({"columns": [(c[0], int(c[1].size)) for c in cols], "wavelets": {n: int(w.size) for n, w in wav.items()}}))
        return
    ing = np.load(out / "ingredients.npz"); nc = len([k for k in ing.files if k.endswith("_imp")])
    cols = [("", ing[f"col{k}_imp"], ing[f"col{k}_sand"]) for k in range(nc)]; wav = {n: ing[f"wav_{n}"] for n in SURVEYS}
    from sim3_features import Featurizer
    fz = Featurizer()
    for i in range(a.start, a.start + a.n):
        rng = np.random.default_rng([a.seed, i, {"pure": 0, "planted": 1, "crop": 2}[a.kind]])
        if a.kind == "crop":
            name = str(rng.choice(list(SURVEYS))); seis = real_crop(rng, name); lab = labels(np.zeros(seis.shape, bool)); meta = {"kind": "crop", "survey": name}
        else:
            seis, lab, meta = build_pure(rng, cols, wav) if a.kind == "pure" else build_planted(rng, wav)
        f = fz.features(seis)
        np.savez_compressed(out / f"{a.kind}_{i:04d}.npz", feat=f.astype(np.float16), **lab, meta=json.dumps(meta),
                            **({"seismic": seis.astype(np.float16)} if a.save_seismic else {}))
        print(a.kind, i, meta, "success rate %.2f" % lab["success"].mean(), flush=True)


if __name__ == "__main__":
    main()
