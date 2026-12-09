#!/usr/bin/env python3
"""Pseudo-well sampler: vertical wells drilled into a truth volume, outside the test blocks.

Wells are the conditioning data for every baseline and model. They are only ever placed in
the *training* region of a fold: outside that fold's test blocks and outside their buffer.

Modes
  random       uniform over the training region, with a minimum spacing between wells
  cross_fault  (needs --fault-block) wells close to the test blocks, half of them in a
               different fault compartment from the test columns they are nearest to and half
               in the same one. This gives the thesis test contrast: same distance, with and
               without a fault in between.

Usage:
  python wells.py --labels synth/faulted_r000/labels.npy --config synth/faulted_r000/audit.toml \
      --split synth/faulted_r000/audit/split.json --fold 0 --n 15 --mode cross_fault \
      --fault-block synth/faulted_r000/fault_block.npy --porosity synth/faulted_r000/porosity.npy \
      --out synth/faulted_r000/wells_f0_n15.npz
"""
from __future__ import annotations

import argparse
import json
import tomllib
from pathlib import Path

import numpy as np
from scipy import ndimage

from parihaka_audit import load_array, to_il_xl_z


def fold_masks(split: dict, fold: int, shape_il_xl):
    """(test, train) boolean maps. Train excludes the test blocks dilated by the buffer."""
    n_il, n_xl = shape_il_xl
    test = np.zeros((n_il, n_xl), bool)
    for b in split["blocks"]:
        if b["fold"] == fold:
            test[b["il0"]:b["il1"], b["xl0"]:b["xl1"]] = True
    buf = int(split["buffer_traces"])
    near = ndimage.maximum_filter(test, size=2 * buf + 1, mode="constant") if buf > 0 else test
    return test, ~near


def block_id_map(split: dict, shape_il_xl):
    ids = np.full(shape_il_xl, -1, np.int32)
    for k, b in enumerate(split["blocks"]):
        ids[b["il0"]:b["il1"], b["xl0"]:b["xl1"]] = k
    return ids


def column_compartment(fault_block: np.ndarray, il, xl, z0, z1):
    """Majority fault compartment over the evaluation window, per column."""
    out = np.empty(len(il), np.int32)
    for k, (i, j) in enumerate(zip(il, xl)):
        out[k] = np.bincount(np.asarray(fault_block[i, j, z0:z1]).astype(np.int64)).argmax()
    return out


def pick_spaced(rng, cand_il, cand_xl, n, min_spacing, taken=()):
    chosen = list(taken)
    order = rng.permutation(len(cand_il))
    picked = []
    for k in order:
        p = (cand_il[k], cand_xl[k])
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 >= min_spacing ** 2 for q in chosen):
            chosen.append(p); picked.append(k)
            if len(picked) == n:
                break
    return np.array(picked, int)


def campaign(rng, labels, lut, z0, z1, H, train, n, min_spacing, p_near=0.7, r_far=25):
    """REGISTRY #34: wells placed like a drilling campaign. round(n/3) exploration wells at random (>= 1), then each
    later well, with probability p_near, 6-25 traces from a randomly chosen earlier successful well (>= H target samples
    in the window; connectivity ignored), otherwise at random; all inside the training area, min_spacing apart."""
    ti, tx = np.nonzero(train)
    hit = lambda i, j: int(lut[np.asarray(labels[i, j, z0:z1]).astype(np.int64)].sum()) >= H
    n_exp = max(1, round(n / 3))
    k = pick_spaced(rng, ti, tx, n_exp, min_spacing)
    chosen = [(int(ti[q]), int(tx[q])) for q in k]
    succ = [c for c in chosen if hit(*c)]
    ok = lambda p: train[p] and all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 >= min_spacing ** 2 for q in chosen)
    tries = 0
    while len(chosen) < n and tries < 200 * n:
        tries += 1
        if succ and rng.random() < p_near:
            c = succ[rng.integers(len(succ))]; r = rng.uniform(min_spacing, r_far); t = rng.uniform(0, 2 * np.pi)
            p = (int(round(c[0] + r * np.cos(t))), int(round(c[1] + r * np.sin(t))))
            if not (0 <= p[0] < train.shape[0] and 0 <= p[1] < train.shape[1]) or not ok(p):
                continue
        else:
            q = rng.integers(ti.size); p = (int(ti[q]), int(tx[q]))
            if not ok(p):
                continue
        chosen.append(p)
        if hit(*p):
            succ.append(p)
    wi, wx = np.array([c[0] for c in chosen]), np.array([c[1] for c in chosen])
    print(f"[wells] campaign: {n_exp} exploration, {len(chosen) - n_exp} later; {len(succ)} of {len(chosen)} successful")
    return wi, wx


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--labels", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--split", required=True)
    ap.add_argument("--fold", type=int, default=0)
    ap.add_argument("--n", type=int, default=15)
    ap.add_argument("--mode", choices=["random", "cross_fault", "campaign"], default="random")
    ap.add_argument("--fault-block")
    ap.add_argument("--porosity")
    ap.add_argument("--min-spacing", type=float, default=6.0, help="traces between wells")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    cfg = tomllib.loads(Path(a.config).read_text())
    split = json.loads(Path(a.split).read_text())
    order = cfg["parihaka"]["axis_order"]
    labels = to_il_xl_z(load_array(a.labels), order, [])
    n_il, n_xl, n_z = labels.shape
    z0, z1 = cfg["decision"]["eval_window_samples"]
    z1 = n_z if z1 == -1 else min(z1, n_z)
    test, train = fold_masks(split, a.fold, (n_il, n_xl))
    rng = np.random.default_rng([a.seed, a.fold, a.n])
    ti, tx = np.nonzero(train)
    if ti.size == 0:
        raise SystemExit("No training region left for this fold (buffer too large for the grid?)")

    if a.mode == "random":
        idx = pick_spaced(rng, ti, tx, a.n, a.min_spacing)
        wi, wx = ti[idx], tx[idx]
    elif a.mode == "campaign":
        from scoring import reservoir_lut
        wi, wx = campaign(rng, labels, reservoir_lut(cfg, labels), z0, z1, cfg["decision"]["net_thickness_samples"], train, a.n, a.min_spacing)
    else:
        if not a.fault_block:
            raise SystemExit("--mode cross_fault needs --fault-block (synthetic truth)")
        fb = to_il_xl_z(load_array(a.fault_block), order, [])
        # training columns within a band just outside the buffer of the test blocks
        dist = ndimage.distance_transform_edt(~test)
        buf = split["buffer_traces"]
        band = train & (dist <= buf + 25)
        bi, bx = np.nonzero(band)
        # nearest test column for each band column, and the two compartments
        _, (ni, nx) = ndimage.distance_transform_edt(~test, return_indices=True)
        sub = rng.choice(bi.size, size=min(bi.size, 4000), replace=False)
        bi, bx = bi[sub], bx[sub]
        c_well = column_compartment(fb, bi, bx, z0, z1)
        c_test = column_compartment(fb, ni[bi, bx], nx[bi, bx], z0, z1)
        across = c_well != c_test
        half = a.n // 2
        k_across = pick_spaced(rng, bi[across], bx[across], half, a.min_spacing)
        taken = list(zip(bi[across][k_across], bx[across][k_across]))
        k_same = pick_spaced(rng, bi[~across], bx[~across], a.n - len(k_across), a.min_spacing, taken)
        wi = np.concatenate([bi[across][k_across], bi[~across][k_same]])
        wx = np.concatenate([bx[across][k_across], bx[~across][k_same]])
        if len(wi) < a.n:  # top up at random if the band was too small
            taken = list(zip(wi, wx))
            idx = pick_spaced(rng, ti, tx, a.n - len(wi), a.min_spacing, taken)
            wi, wx = np.concatenate([wi, ti[idx]]), np.concatenate([wx, tx[idx]])
        print(f"[wells] cross_fault: {len(k_across)} across a fault from the nearest test column, "
              f"{len(k_same)} on the same side, {a.n - len(k_across) - len(k_same)} random top-up")

    out = {"il": wi.astype(np.int32), "xl": wx.astype(np.int32),
           "facies": np.stack([np.asarray(labels[i, j, :]) for i, j in zip(wi, wx)]).astype(np.int8),
           "fold": a.fold, "mode": a.mode, "seed": a.seed, "window": np.array([z0, z1])}
    if a.porosity:
        por = to_il_xl_z(load_array(a.porosity), order, [])
        out["porosity"] = np.stack([np.asarray(por[i, j, :]) for i, j in zip(wi, wx)]).astype(np.float32)
    if a.fault_block:
        fb = to_il_xl_z(load_array(a.fault_block), order, [])
        out["compartment"] = column_compartment(fb, wi, wx, z0, z1)
    assert not test[wi, wx].any(), "a well landed in a test block"
    np.savez_compressed(a.out, **out)
    print(f"[wells] {len(wi)} wells ({a.mode}, fold {a.fold}) -> {a.out}")


if __name__ == "__main__":
    main()
