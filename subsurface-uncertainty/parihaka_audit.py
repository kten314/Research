#!/usr/bin/env python3
"""Phase 1 data audit for the Parihaka seismic + facies-label volumes.

What it answers (see claude/decision-spec.md in the project):
  * Is the data what we think it is?  (shape, axis order, label coding, amplitude health)
  * Where does each facies sit vertically?  -> choose the evaluation window
  * How thick and how connected is the "sand-prone" class?  -> choose H and A
  * What is the success base rate for each (H, A)?  -> is the decision non-trivial?
  * Where are the major lateral discontinuities?  -> which holdout blocks test the thesis
  * A frozen 4x4 block holdout with buffers and balanced folds.

Usage:
  python parihaka_audit.py --seismic data_train.npz --labels labels_train.npz \
      --config phase1.toml --out audit_parihaka

Inputs may be .npy (memory-mapped), .npz (pass --seismic-key/--labels-key if the
archive holds several arrays) or SEG-Y (needs `pip install segyio`).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import time
import tomllib
from pathlib import Path

import numpy as np
from scipy import ndimage

CHUNK_IL = 32  # inlines processed per chunk; lower it if memory is tight


# --------------------------------------------------------------------------- io
def load_array(path: str, key: str | None = None) -> np.ndarray:
    p = Path(path)
    suf = p.suffix.lower()
    if suf == ".npy":
        return np.load(p, mmap_mode="r", allow_pickle=False)
    if suf == ".npz":
        z = np.load(p, allow_pickle=False)
        if key is None:
            if len(z.files) == 1:
                key = z.files[0]
            else:
                named = [k for k in z.files if k.lower() in ("data", "labels", "seismic", "label")]
                if len(named) == 1:
                    key = named[0]
                else:
                    sys.exit(f"{p} holds several arrays {z.files}; pass the one to use with --seismic-key / --labels-key")
            print(f"[audit] {p.name}: using array '{key}'")
        return z[key]
    if suf in (".sgy", ".segy"):
        try:
            import segyio
        except ImportError:
            sys.exit("SEG-Y input needs `pip install segyio`")
        return segyio.tools.cube(str(p))  # (il, xl, z)
    sys.exit(f"Unsupported file type: {p}")


def to_il_xl_z(arr: np.ndarray, order: str, notes: list[str]) -> np.ndarray:
    """Return a view ordered (inline, crossline, time)."""
    if arr.ndim != 3:
        sys.exit(f"Expected a 3D array, got shape {arr.shape}")
    if order == "auto":
        z_ax = int(np.argmax(arr.shape))
        rest = [a for a in range(3) if a != z_ax]
        perm = (rest[0], rest[1], z_ax)
        notes.append(
            f"axis_order=auto: shape {arr.shape} -> treated axis {z_ax} (longest) as time, "
            f"axis {rest[0]} as inline, axis {rest[1]} as crossline. CHECK THIS on a section plot."
        )
    else:
        toks = _parse_compact(order.replace(",", "").replace(" ", ""))
        perm = (toks.index("il"), toks.index("xl"), toks.index("z"))
    return np.transpose(arr, perm)


def _parse_compact(order: str) -> list[str]:
    toks, i = [], 0
    while i < len(order):
        if order.startswith("il", i) or order.startswith("xl", i):
            toks.append(order[i:i + 2]); i += 2
        elif order[i] == "z":
            toks.append("z"); i += 1
        else:
            sys.exit(f"Cannot parse axis_order '{order}'")
    if sorted(toks) != ["il", "xl", "z"]:
        sys.exit(f"axis_order '{order}' must contain il, xl and z once each")
    return toks


def chunks(n_il: int):
    for s in range(0, n_il, CHUNK_IL):
        yield s, min(s + CHUNK_IL, n_il)


# ------------------------------------------------------------------- analysis
def amplitude_health(seis: np.ndarray, rng: np.random.Generator) -> dict:
    n = seis.size
    idx = rng.choice(n, size=min(2_000_000, n), replace=False)
    sample = np.asarray(seis.reshape(-1)[np.sort(idx)], dtype=np.float64)
    finite = np.isfinite(sample)
    s = sample[finite]
    absmax = float(np.max(np.abs(s))) if s.size else float("nan")
    return {
        "dtype": str(seis.dtype),
        "nonfinite_fraction_sampled": float(1 - finite.mean()),
        "percentiles": {str(q): float(np.percentile(s, q)) for q in (0.1, 1, 5, 50, 95, 99, 99.9)},
        "mean": float(s.mean()), "std": float(s.std()), "abs_max_sampled": absmax,
        "fraction_at_abs_max_sampled": float(np.mean(np.abs(s) >= 0.999 * absmax)),
        "zero_fraction_sampled": float(np.mean(s == 0)),
    }


def detect_label_base(labels: np.ndarray, k: int) -> tuple[int, np.ndarray]:
    counts = np.zeros(k + 2, dtype=np.int64)
    for a, b in chunks(labels.shape[0]):
        c = np.bincount(np.asarray(labels[a:b]).reshape(-1).astype(np.int64), minlength=k + 2)
        if c.size > counts.size:
            sys.exit(f"Label value {c.size - 1} exceeds the {k} classes in the config")
        counts[: c.size] += c
    lo = int(np.nonzero(counts)[0].min())
    hi = int(np.nonzero(counts)[0].max())
    base = 0 if lo == 0 else 1
    if hi - base >= k:
        sys.exit(f"Labels span {lo}..{hi}; does not fit {k} classes with base {base}")
    return base, counts[base: base + k]


def runs_max(mask: np.ndarray) -> np.ndarray:
    """Longest run of True along the last axis, per trace."""
    c = np.cumsum(mask, axis=-1, dtype=np.int32)
    reset = np.maximum.accumulate(np.where(~mask, c, 0), axis=-1)
    return (c - reset).max(axis=-1)


LOCAL = 15  # traces: neighbourhood a discontinuity must stand out from


def coherence_map(seis: np.ndarray, z0: int, z1: int, half: int, win: int):
    """Two maps from 1 - semblance (3D, half-width `half` traces, `win` samples) over [z0, z1):

    mean     : depth-averaged discontinuity (smooth overview, used for plots)
    lineament: 95th percentile over depth of the *local contrast* (discontinuity minus its
               LOCAL x LOCAL lateral mean at the same depth). A dipping fault crosses any one
               trace column over only a short depth range, so a depth average washes it out;
               on synthetic volumes with known faults this statistic separates fault columns
               far better (AUC 0.72 vs 0.23 for the mean).
    semblance = mean_z(mean_tr(a)^2) / mean_{tr,z}(a^2).
    """
    n_il, n_xl, _ = seis.shape
    mean = np.zeros((n_il, n_xl), dtype=np.float32)
    lin = np.zeros((n_il, n_xl), dtype=np.float32)
    size_tr = 2 * half + 1
    halo = half + LOCAL // 2 + 1
    for a, b in chunks(n_il):
        a0, b0 = max(0, a - halo), min(n_il, b + halo)
        blk = np.asarray(seis[a0:b0, :, z0:z1], dtype=np.float32)
        m1 = ndimage.uniform_filter(blk, size=(size_tr, size_tr, 1), mode="nearest")
        num = ndimage.uniform_filter1d(m1 * m1, size=win, axis=2, mode="nearest")
        den = ndimage.uniform_filter(blk * blk, size=(size_tr, size_tr, win), mode="nearest")
        s = np.divide(num, den, out=np.ones_like(num), where=den > 1e-12)
        d = 1.0 - np.clip(s, 0, 1)
        contrast = d - ndimage.uniform_filter(d, size=(LOCAL, LOCAL, 1), mode="nearest")
        rows = slice(a - a0, a - a0 + (b - a))
        mean[a:b] = d.mean(axis=2)[rows]
        lin[a:b] = np.percentile(contrast[rows], 95, axis=2)
    return mean, lin


def connected_success(sand: np.ndarray, h_list, a_list, stride: int):
    """Per-trace count of sand samples that sit in connected bodies with footprint >= A.

    Returns {A: per-trace count array} on the (possibly strided) lateral grid.
    """
    s = sand[::stride, ::stride, :]
    lab, n = ndimage.label(s, structure=ndimage.generate_binary_structure(3, 1))
    n_il, n_xl, _ = s.shape
    nz = np.nonzero(lab)
    col = (nz[0].astype(np.int64) * n_xl + nz[1])
    keys = np.unique(lab[nz].astype(np.int64) * (n_il * n_xl) + col)
    footprint = np.bincount(keys // (n_il * n_xl), minlength=n + 1)  # columns per body
    footprint *= stride * stride  # back to full-resolution trace units (approximate)
    out = {}
    for A in a_list:
        ok = footprint >= A
        ok[0] = False
        out[A] = ok[lab].sum(axis=2)
    del lab
    return out, n


# --------------------------------------------------------------------- holdout
def make_blocks(n_il, n_xl, grid, buffer):
    gi, gx = grid
    il_edges = np.linspace(0, n_il, gi + 1).astype(int)
    xl_edges = np.linspace(0, n_xl, gx + 1).astype(int)
    blocks = []
    for i in range(gi):
        for j in range(gx):
            blocks.append({
                "block": f"B{i}{j}", "il0": int(il_edges[i]), "il1": int(il_edges[i + 1]),
                "xl0": int(xl_edges[j]), "xl1": int(xl_edges[j + 1]),
            })
    small = [b for b in blocks if min(b["il1"] - b["il0"], b["xl1"] - b["xl0"]) <= 2 * buffer]
    return blocks, small


def assign_folds(blocks, n_folds, seed):
    """Stratified fold assignment.

    Strata = (contains reservoir, high discontinuity). Within each stratum, blocks are dealt
    to the fold that has the fewest of that stratum so far (ties: fewest blocks overall, then
    least reservoir), so every fold gets its share of reservoir-bearing and fault-cut blocks.
    """
    rng = np.random.default_rng(seed)
    count = {f: {"all": 0, "sand": 0.0} for f in range(n_folds)}
    per_stratum = {}
    strata = sorted({(b["has_reservoir"], b["high_discontinuity"]) for b in blocks}, reverse=True)
    for st in strata:  # rarest/most important strata first: (True, True) ... (False, False)
        members = [b for b in blocks if (b["has_reservoir"], b["high_discontinuity"]) == st]
        members.sort(key=lambda b: (-b["sand_fraction"], rng.random()))
        per_stratum[st] = {f: 0 for f in range(n_folds)}
        for b in members:
            f = min(range(n_folds), key=lambda f: (per_stratum[st][f], count[f]["all"], count[f]["sand"], f))
            b["fold"] = f
            per_stratum[st][f] += 1; count[f]["all"] += 1; count[f]["sand"] += b["sand_fraction"]
    return blocks


def fold_summary(blocks, n_folds):
    rows = []
    for f in range(n_folds):
        bs = [b for b in blocks if b["fold"] == f]
        cand = sum(b["n_candidates"] for b in bs)
        hits = sum(b["n_candidates"] * b["base_rate_selected"] for b in bs if b["n_candidates"])
        rows.append({"fold": f, "blocks": len(bs), "reservoir_blocks": sum(b["has_reservoir"] for b in bs),
                     "high_disc_blocks": sum(b["high_discontinuity"] for b in bs),
                     "both": sum(b["has_reservoir"] and b["high_discontinuity"] for b in bs),
                     "candidates": cand, "base_rate": hits / cand if cand else float("nan")})
    return rows


# ------------------------------------------------------------------------ plots
def plots(out: Path, profile, names, sand_total, disc, blocks, base_tbl, h_list, a_list, lineament=None):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return ["matplotlib not installed: plots skipped"]
    z = np.arange(profile.shape[0])
    frac = profile / np.maximum(profile.sum(axis=1, keepdims=True), 1)
    fig, ax = plt.subplots(figsize=(6, 8))
    left = np.zeros_like(z, dtype=float)
    for k, nm in enumerate(names):
        ax.fill_betweenx(z, left, left + frac[:, k], label=nm, step="mid")
        left += frac[:, k]
    ax.invert_yaxis(); ax.set_xlim(0, 1)
    ax.set_xlabel("Fraction of traces"); ax.set_ylabel("Time sample")
    ax.set_title("Facies by time sample"); ax.legend(fontsize=7, loc="lower right")
    fig.tight_layout(); fig.savefig(out / "class_profile.png", dpi=130); plt.close(fig)

    def block_overlay(ax):
        for b in blocks:
            ax.add_patch(plt.Rectangle((b["xl0"], b["il0"]), b["xl1"] - b["xl0"], b["il1"] - b["il0"],
                                       fill=False, lw=0.8, ec="k"))
            ax.text((b["xl0"] + b["xl1"]) / 2, (b["il0"] + b["il1"]) / 2,
                    f'{b["block"]}\nf{b["fold"]}', ha="center", va="center", fontsize=7)

    for arr, title, fname, cmap in ((sand_total, "Sand-prone samples per trace", "sand_map.png", "viridis"),
                                    (disc, "Discontinuity (1 - semblance), window mean", "discontinuity_map.png", "magma"),
                                    *(((lineament, "Lineaments: p95 over depth of local discontinuity contrast",
                                        "lineament_map.png", "magma"),) if lineament is not None else ())):
        fig, ax = plt.subplots(figsize=(8, 7))
        im = ax.imshow(arr, origin="lower", aspect="auto", cmap=cmap,
                       vmax=np.percentile(arr, 99))
        block_overlay(ax); ax.set_xlabel("Crossline index"); ax.set_ylabel("Inline index")
        ax.set_title(title); fig.colorbar(im, ax=ax, shrink=0.8)
        fig.tight_layout(); fig.savefig(out / fname, dpi=130); plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 4))
    for A in a_list:
        ax.plot(h_list, [base_tbl[A][H] for H in h_list], marker="o", label=f"A ≥ {A} traces")
    ax.axhspan(0.2, 0.5, color="0.9", zorder=0)
    ax.set_xlabel("H: min net sand-prone samples"); ax.set_ylabel("Success base rate")
    ax.set_title("Base rate of drilling success (all candidates)"); ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(out / "base_rate.png", dpi=130); plt.close(fig)
    return []


# ------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seismic", help="required unless --reuse-maps is given")
    ap.add_argument("--reuse-maps", metavar="AUDIT_DIR",
                    help="reuse discontinuity/lineament maps and amplitude stats from an earlier audit of the same "
                         "volume (they do not depend on H, A, C or the reservoir classes); skips the seismic pass")
    ap.add_argument("--labels", required=True)
    ap.add_argument("--seismic-key"); ap.add_argument("--labels-key")
    ap.add_argument("--config", default="phase1.toml")
    ap.add_argument("--out", default="audit_parihaka")
    ap.add_argument("--cc-stride", type=int, default=1,
                    help="lateral decimation for the connectivity analysis (2 cuts memory ~4x)")
    args = ap.parse_args()

    t0 = time.time()
    cfg = tomllib.loads(Path(args.config).read_text())
    dec, pcfg, hcfg = cfg["decision"], cfg["parihaka"], cfg["holdout"]
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    notes: list[str] = []
    rng = np.random.default_rng(hcfg["seed"])

    reuse = Path(args.reuse_maps) if args.reuse_maps else None
    if not (args.seismic or reuse):
        sys.exit("Give --seismic, or --reuse-maps with an earlier audit folder")
    labels = to_il_xl_z(load_array(args.labels, args.labels_key), pcfg["axis_order"], notes if reuse else [])
    if reuse:
        prev = json.loads((reuse / "audit.json").read_text())
        if tuple(prev["shape_il_xl_z"]) != labels.shape:
            sys.exit(f"--reuse-maps audit has shape {prev['shape_il_xl_z']}, labels are {labels.shape}")
        if prev["eval_window_samples"] != list(dec["eval_window_samples"]) and dec["eval_window_samples"][1] != -1:
            if prev["eval_window_samples"][0] != dec["eval_window_samples"][0] or prev["eval_window_samples"][1] != dec["eval_window_samples"][1]:
                sys.exit("--reuse-maps: the evaluation window changed, so the coherence maps must be recomputed")
        seis = None
        amp = prev["amplitude"]
        notes.append(f"Seismic maps and amplitude statistics reused from {reuse} (same volume and window).")
    else:
        seis = to_il_xl_z(load_array(args.seismic, args.seismic_key), pcfg["axis_order"], notes)
        if seis.shape != labels.shape:
            sys.exit(f"Seismic {seis.shape} and labels {labels.shape} differ after reordering")
    n_il, n_xl, n_z = labels.shape
    names = pcfg["class_names"]; k = len(names)
    print(f"[audit] volume (il, xl, z) = {labels.shape}")

    # 1. amplitude health
    if seis is not None:
        amp = amplitude_health(seis, rng)

    # 2. labels
    base, counts = detect_label_base(labels, k)
    notes.append(f"Labels are {base}-based; class i in the config = label value i+{base}.")
    lut_sand = np.zeros(k + base, dtype=bool)
    lut_mixed = np.zeros(k + base, dtype=bool)
    for nm in pcfg["sand_prone"]:
        lut_sand[names.index(nm) + base] = True
    for nm in pcfg["mixed"]:
        lut_mixed[names.index(nm) + base] = True

    z0, z1 = dec["eval_window_samples"]
    z1 = n_z if z1 == -1 else z1
    if not 0 <= z0 < n_z:
        sys.exit(f"eval_window_samples starts at {z0}, but the volume has only {n_z} time samples.")
    if z1 > n_z:
        notes.append(f"eval_window_samples ends at {z1} but the volume has {n_z} samples; clipped to {n_z}.")
        z1 = n_z
    profile = np.zeros((n_z, k), dtype=np.int64)
    sand_total = np.zeros((n_il, n_xl), dtype=np.int32)
    sand_run = np.zeros((n_il, n_xl), dtype=np.int32)
    sand_mixed_total = np.zeros((n_il, n_xl), dtype=np.int32)
    amp_sum = np.zeros(k); amp_sq = np.zeros(k)
    sand = np.zeros((n_il, n_xl, z1 - z0), dtype=bool)
    for a, b in chunks(n_il):
        L = np.asarray(labels[a:b]).astype(np.int64)
        S = np.asarray(seis[a:b], dtype=np.float64) if seis is not None else None
        for c in range(k):
            m = L == c + base
            profile[:, c] += m.sum(axis=(0, 1))
            if S is not None:
                amp_sum[c] += np.abs(S[m]).sum(); amp_sq[c] += (S[m] ** 2).sum()
        w = lut_sand[L[:, :, z0:z1]]
        sand[a:b] = w
        sand_total[a:b] = w.sum(axis=2)
        sand_run[a:b] = runs_max(w)
        sand_mixed_total[a:b] = (w | lut_mixed[L[:, :, z0:z1]]).sum(axis=2)
    class_stats = []
    for c, nm in enumerate(names):
        nvox = int(counts[c])
        zs = np.nonzero(profile[:, c])[0]
        class_stats.append({
            "class": nm, "label_value": c + base, "voxels": nvox,
            "fraction": nvox / counts.sum(),
            "z_first": int(zs.min()) if zs.size else None, "z_last": int(zs.max()) if zs.size else None,
            "mean_abs_amp": (amp_sum[c] / max(nvox, 1)) if seis is not None else prev["classes"][c]["mean_abs_amp"],
            "rms_amp": float(np.sqrt(amp_sq[c] / max(nvox, 1))) if seis is not None else prev["classes"][c]["rms_amp"],
            "sand_prone": nm in pcfg["sand_prone"], "mixed": nm in pcfg["mixed"],
        })

    # 3. connectivity + base rates on the candidate lattice
    print("[audit] connectivity analysis ...")
    h_list, a_list = dec["net_thickness_sweep_samples"], dec["min_footprint_sweep_traces"]
    A_sel, H_sel = dec["min_footprint_traces"], dec["net_thickness_samples"]
    a_all = sorted(set(a_list) | {A_sel}); h_all = sorted(set(h_list) | {H_sel})
    st = args.cc_stride
    est_gb = sand[::st, ::st].size * 4 / 1e9
    print(f"[audit]   label array ~{est_gb:.1f} GB (use --cc-stride 2 if this is too much)")
    conn_counts, n_bodies = connected_success(sand, h_all, a_all, st)
    sp = dec["candidate_spacing_traces"]
    cand = np.zeros((n_il, n_xl), dtype=bool)
    cand[sp // 2::sp, sp // 2::sp] = True
    cand_s = cand[::st, ::st]
    base_tbl = {A: {H: float((conn_counts[A][cand_s] >= H).mean()) for H in h_all} for A in a_all}
    del sand

    # 4. discontinuity proxy
    if reuse:
        disc, lineament = np.load(reuse / "discontinuity_map.npy"), np.load(reuse / "lineament_map.npy")
    else:
        print("[audit] coherence ...")
        disc, lineament = coherence_map(seis, z0, z1, hcfg["coherence_trace_halfwidth"], hcfg["coherence_window_samples"])
    # Block flags use the lineament map (see coherence_map): sharp, locally anomalous
    # discontinuities, so they are not driven by overall noise level or dipping-fault smearing.
    lin_thr = float(np.percentile(lineament, 90))

    # 5. holdout blocks
    blocks, small = make_blocks(n_il, n_xl, hcfg["grid"], hcfg["buffer_traces"])
    if small:
        notes.append(f"Blocks {[b['block'] for b in small]} are not wider than 2x buffer; reduce grid or buffer.")
    sel_cnt = conn_counts[A_sel]
    for b in blocks:
        sl = (slice(b["il0"], b["il1"]), slice(b["xl0"], b["xl1"]))
        cs = cand_s[b["il0"] // st: -(-b["il1"] // st), b["xl0"] // st: -(-b["xl1"] // st)]
        cc = sel_cnt[b["il0"] // st: -(-b["il1"] // st), b["xl0"] // st: -(-b["xl1"] // st)]
        b["sand_fraction"] = float(sand_total[sl].sum() / ((b["il1"] - b["il0"]) * (b["xl1"] - b["xl0"]) * (z1 - z0)))
        b["discontinuity_mean"] = float(disc[sl].mean())
        b["discontinuity_p90"] = float(np.percentile(disc[sl], 90))
        b["lineament_fraction"] = float((lineament[sl] > lin_thr).mean())
        b["n_candidates"] = int(cs.sum())
        b["base_rate_selected"] = float((cc[cs] >= H_sel).mean()) if cs.any() else float("nan")
        b["reservoir_trace_share"] = float((cc >= H_sel).mean())
        b["has_reservoir"] = bool(b["reservoir_trace_share"] >= hcfg.get("min_reservoir_share", 0.05))
    lin_hi = np.percentile([b["lineament_fraction"] for b in blocks], 75)
    for b in blocks:
        b["high_discontinuity"] = bool(b["lineament_fraction"] >= lin_hi and b["lineament_fraction"] > 0)
    n_folds = hcfg["n_folds"]
    assign_folds(blocks, n_folds, hcfg["seed"])
    folds = fold_summary(blocks, n_folds)
    n_res = sum(b["has_reservoir"] for b in blocks)
    n_both = sum(b["has_reservoir"] and b["high_discontinuity"] for b in blocks)
    if n_res < n_folds:
        notes.append(f"Only {n_res} blocks contain reservoir (>= {hcfg.get('min_reservoir_share', 0.05):.0%} of traces "
                     f"with >= H samples) for {n_folds} folds: some test folds have no reservoir. "
                     "Use a finer grid or fewer folds.")
    if n_both < n_folds:
        notes.append(f"Only {n_both} blocks have both reservoir and a high-discontinuity flag: the thesis test "
                     "(does uncertainty track discontinuities?) has little data on this volume.")

    split_spec = {
        "shape_il_xl_z": [n_il, n_xl, n_z], "grid": hcfg["grid"], "buffer_traces": hcfg["buffer_traces"],
        "n_folds": n_folds, "seed": hcfg["seed"], "reservoir_classes": pcfg["sand_prone"],
        "eval_window_samples": [z0, z1], "H": H_sel, "A": A_sel,
        "blocks": [{kk: b[kk] for kk in ("block", "il0", "il1", "xl0", "xl1", "fold", "has_reservoir",
                                          "high_discontinuity")} for b in blocks],
    }
    split_hash = hashlib.sha256(json.dumps(split_spec, sort_keys=True).encode()).hexdigest()[:16]
    split_spec["hash"] = split_hash
    (out / "split.json").write_text(json.dumps(split_spec, indent=2))
    with open(out / "blocks.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(blocks[0].keys())); w.writeheader(); w.writerows(blocks)
    np.save(out / "discontinuity_map.npy", disc)
    np.save(out / "lineament_map.npy", lineament)
    np.save(out / "sand_samples_per_trace.npy", sand_total)

    # 6. thickness summary for choosing H
    def pct(a):
        return {str(q): float(np.percentile(a, q)) for q in (10, 25, 50, 75, 90)}
    has_sand = sand_total > 0
    thickness = {
        "traces_with_any_sand_prone": float(has_sand.mean()),
        "total_sand_samples_per_trace_given_any": pct(sand_total[has_sand]) if has_sand.any() else {},
        "longest_run_samples_given_any": pct(sand_run[has_sand]) if has_sand.any() else {},
        "with_mixed_traces_with_any": float((sand_mixed_total > 0).mean()),
    }

    plot_notes = plots(out, profile, names, sand_total, disc, blocks, base_tbl, h_all, a_all, lineament)
    notes += plot_notes
    result = {
        "inputs": {"seismic": args.seismic, "labels": args.labels, "reused_maps_from": str(reuse) if reuse else None},
        "shape_il_xl_z": [n_il, n_xl, n_z], "eval_window_samples": [z0, z1],
        "amplitude": amp, "label_base": base, "classes": class_stats,
        "sand_prone_thickness": thickness, "connected_bodies": int(n_bodies), "cc_stride": st,
        "base_rate_by_A_then_H": {str(A): {str(H): v for H, v in d.items()} for A, d in base_tbl.items()},
        "selected": {"H": H_sel, "A": A_sel, "base_rate": base_tbl[A_sel][H_sel]},
        "reservoir_classes": pcfg["sand_prone"], "folds": folds,
        "split_hash": split_hash, "notes": notes, "runtime_s": round(time.time() - t0, 1),
    }
    (out / "audit.json").write_text(json.dumps(result, indent=2, default=float))
    write_report(out, result, blocks, h_all, a_all, base_tbl, folds)
    print(f"[audit] done in {result['runtime_s']} s -> {out}/report.md")


def write_report(out: Path, r: dict, blocks, h_all, a_all, base_tbl, folds):
    L = [f"# Parihaka audit\n", f"Volume (inline, crossline, time) = {tuple(r['shape_il_xl_z'])}; "
         f"evaluation window samples {r['eval_window_samples']}; split hash `{r['split_hash']}`.\n"]
    if r["notes"]:
        L.append("## Check these first\n" + "\n".join(f"- {n}" for n in r["notes"]) + "\n")
    a = r["amplitude"]
    L.append("## Amplitude health\n"
             f"dtype {a['dtype']}; non-finite {a['nonfinite_fraction_sampled']:.2e}; zeros {a['zero_fraction_sampled']:.3f}; "
             f"at |max| {a['fraction_at_abs_max_sampled']:.2e} (clipping if this is large); "
             f"p1/p50/p99 = {a['percentiles']['1']:.3g} / {a['percentiles']['50']:.3g} / {a['percentiles']['99']:.3g}.\n")
    L.append("## Classes\n| value | class | fraction | first–last sample | RMS amp | role |\n|---|---|---|---|---|---|")
    for c in r["classes"]:
        role = "sand-prone" if c["sand_prone"] else ("mixed" if c["mixed"] else "")
        L.append(f"| {c['label_value']} | {c['class']} | {c['fraction']:.3f} | {c['z_first']}–{c['z_last']} | "
                 f"{c['rms_amp']:.3g} | {role} |")
    L.append("\nSee `class_profile.png` to pick the evaluation window.\n")
    t = r["sand_prone_thickness"]
    mixed_txt = (f" ({t['with_mixed_traces_with_any']:.2%} if the mixed classes count)"
                 if any(c["mixed"] for c in r["classes"]) else "")
    L.append(f"## Reservoir thickness (samples, within window)\nReservoir classes: {', '.join(r['reservoir_classes'])}.\n\n"
             f"Traces with any reservoir: {t['traces_with_any_sand_prone']:.2%}{mixed_txt}.\n\n"
             f"Total per trace (given any): {t.get('total_sand_samples_per_trace_given_any')}\n\n"
             f"Longest continuous run (given any): {t.get('longest_run_samples_given_any')}\n")
    L.append(f"## Success base rate on the candidate lattice ({r['connected_bodies']} connected bodies)\n"
             "| A (min footprint, traces) | " + " | ".join(f"H={H}" for H in h_all) + " |\n|---|" + "---|" * len(h_all))
    for A in a_all:
        L.append(f"| {A} | " + " | ".join(f"{base_tbl[A][H]:.2f}" for H in h_all) + " |")
    s = r["selected"]
    L.append(f"\nSelected H={s['H']}, A={s['A']} gives base rate **{s['base_rate']:.2f}** (target 0.20–0.50).\n")
    L.append("High-discontinuity = top quartile of blocks by fraction of traces on sharp lineaments (95th-percentile-over-"
             "depth local coherence contrast above the volume's 90th percentile; see `lineament_map.png`). "
             "These are the blocks that test the thesis.\n")
    L.append("## Holdout blocks\n| block | fold | reservoir fraction | traces with ≥H | has reservoir | lineament fraction | high-disc. | candidates | base rate |\n|---|---|---|---|---|---|---|---|---|")
    for b in blocks:
        L.append(f"| {b['block']} | {b['fold']} | {b['sand_fraction']:.3f} | {b['reservoir_trace_share']:.2f} | "
                 f"{'yes' if b['has_reservoir'] else ''} | {b['lineament_fraction']:.3f} | "
                 f"{'yes' if b['high_discontinuity'] else ''} | {b['n_candidates']} | {b['base_rate_selected']:.2f} |")
    L.append("\n## Folds (stratified on reservoir presence and discontinuity)\n"
             "| fold | blocks | with reservoir | high-disc. | both | candidates | base rate |\n|---|---|---|---|---|---|---|")
    for f in folds:
        L.append(f"| {f['fold']} | {f['blocks']} | {f['reservoir_blocks']} | {f['high_disc_blocks']} | {f['both']} | "
                 f"{f['candidates']} | {f['base_rate']:.2f} |")
    L.append("\nPlots: `class_profile.png`, `sand_map.png`, `discontinuity_map.png`, `lineament_map.png`, `base_rate.png`. "
             "Split frozen in `split.json`.\n")
    (out / "report.md").write_text("\n".join(L))


if __name__ == "__main__":
    main()
