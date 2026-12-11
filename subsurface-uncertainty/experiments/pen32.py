#!/usr/bin/env python3
"""REGISTRY #32: Penobscot (Zenodo 3924682, Baroni et al. 2019, CC BY 4.0) as the third, blind survey.

  python experiments/pen32.py inspect H5                         print the HDF5 layout (no values beyond shapes/dtypes)
  python experiments/pen32.py prepare --seismic-key K --labels-key K [--order ...] H5 OUT_DIR
        -> OUT_DIR/pen_seismic.npy (il, xl, z float32), pen_labels.npy (il, xl, z uint8), pen_rules.json, pen.toml
  python experiments/pen32.py bench OUT_DIR                     audit -> split, wells 5/15/40/300 x 4 folds, ik_mapblk, scores
Rules as registered in #32 (the second-dataset rules; F3's target rule; H from {5,10,15,20,25,40}, extended to
{60,80,120,160,240} only if none gives a base rate in 0.15-0.5; base rate = share of window traces whose count of
target samples in connected bodies with footprint >= 25 traces is >= H).
"""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
H_SET, H_EXT, A_RULE = (5, 10, 15, 20, 25, 40), (60, 80, 120, 160, 240), 25


def inspect(a):
    import h5py
    def show(name, obj):
        if isinstance(obj, h5py.Dataset):
            print("DS", name, obj.shape, obj.dtype, dict(list(obj.attrs.items())[:5]))
        else:
            print("GR", name, dict(list(obj.attrs.items())[:5]))
    with h5py.File(a.h5, "r") as f:
        print("ROOT attrs", dict(list(f.attrs.items())[:10])); f.visititems(show)


def prepare(a):
    import h5py
    from scoring import success_counts
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    with h5py.File(a.h5, "r") as f:
        S = np.asarray(f[a.seismic_key], np.float32); L = np.asarray(f[a.labels_key])
    if S.ndim == L.ndim + 1 and S.shape[-1] == 1:
        S = S[..., 0]                                                       # Penobscot 'features' carries a channel axis
    perm = [a.order.split(",").index(k) for k in ("il", "xl", "z")]
    S, L = S.transpose(perm), L.transpose(perm)
    assert S.shape == L.shape, (S.shape, L.shape)
    L = L.astype(np.int16)
    vals = [int(v) for v in np.unique(L)]
    unl = [v for v in vals if v < 0 or (a.unlabelled is not None and v == a.unlabelled)]
    lab_any = ~np.isin(L, unl) if unl else np.ones(L.shape, bool)
    zz = np.nonzero(lab_any.any((0, 1)))[0]; z0, z1 = int(zz[0]), int(zz[-1]) + 1          # labelled extent
    classes = [v for v in vals if v not in unl]
    Lw = L[:, :, z0:z1]
    frac = {c: float((Lw == c).mean()) for c in classes}
    pres = {c: float((Lw == c).any(-1).mean()) for c in classes}
    eligible = [c for c in classes if pres[c] >= 0.25]
    target = min(eligible, key=lambda c: frac[c])
    tgt = Lw == target
    rate = {}
    for H in H_SET + H_EXT:
        rate[H] = float((success_counts(tgt, H, A_RULE) >= H).mean())
    ok = [H for H in H_SET if 0.15 <= rate[H] <= 0.5]
    hset = H_SET if ok else H_EXT
    okx = [H for H in hset if 0.15 <= rate[H] <= 0.5]
    H = min(hset, key=lambda h: (abs(rate[h] - 0.25), h)) if okx else None
    res = {"shape_il_xl_z": list(L.shape), "classes": {str(c): {"volume_fraction_in_window": frac[c], "trace_presence": pres[c]} for c in classes},
           "unlabelled_values": unl, "window": [z0, z1], "target_class": int(target), "base_rate_at_A25": {str(k): v for k, v in rate.items()},
           "H_set_used": list(hset), "H": H, "rule2_pass": H is not None}
    np.save(out / "pen_seismic.npy", S); np.save(out / "pen_labels.npy", L.astype(np.uint8) if min(vals) >= 0 else (L - min(vals)).astype(np.uint8))
    if min(vals) < 0:
        res["label_offset_added"] = -min(vals)
    (out / "pen_rules.json").write_text(json.dumps(res, indent=1))
    names = [f"c{c}" for c in range(int(np.load(out / "pen_labels.npy", mmap_mode="r").max()) + 1)]
    tname = f"c{target + res.get('label_offset_added', 0)}"
    cfg = Path(a.template).read_text()
    cfg = cfg.replace('eval_window_samples = [0, -1]    # F3: whole trace (REGISTRY rule)', f'eval_window_samples = [{z0}, {z1}]    # Penobscot: labelled extent (#32)')
    import re
    cfg = re.sub(r"\nnet_thickness_samples = \d+", f"\nnet_thickness_samples = {H if H else 20}", cfg)
    cfg = re.sub(r'class_names = \[[^\]]*\]', "class_names = [" + ", ".join(f'"{n}"' for n in names) + "]", cfg)
    cfg = re.sub(r'sand_prone = \[[^\]]*\]', f'sand_prone = ["{tname}"]', cfg)
    (out / "pen.toml").write_text(cfg)
    print(json.dumps(res, indent=1)); print("PREP32", hashlib.sha256(cfg.encode()).hexdigest()[:12], flush=True)


def bench(a):
    """audit (split + lineament), then for each fold and count: wells, ik_mapblk (16 realizations), scoring; as the F3 benchmark."""
    out = Path(a.out); py = sys.executable; cfg = str(out / "pen.toml"); lab = str(out / "pen_labels.npy"); au = out / "audit"
    def run(*args):
        r = subprocess.run([py, *map(str, args)], capture_output=True, text=True, cwd=str(ROOT))
        if r.returncode:
            print(r.stdout[-2000:], r.stderr[-3000:], flush=True); raise SystemExit(f"failed: {args[:2]}")
        return r.stdout
    if not (au / "split.json").exists():
        print(run(ROOT / "parihaka_audit.py", "--seismic", out / "pen_seismic.npy", "--labels", lab, "--config", cfg, "--out", au)[-1500:], flush=True)
    print("SPLIT32", json.loads((au / "split.json").read_text())["hash"], flush=True)
    bd = out / "bench"; bd.mkdir(exist_ok=True)
    for n in a.counts:
        for f in a.folds:
            w = bd / f"wells_n{n}_f{f}.npz"
            if not w.exists():
                run(ROOT / "wells.py", "--labels", lab, "--config", cfg, "--split", au / "split.json", "--fold", f, "--n", n, "--mode", "random", "--out", w)
            sd = bd / "scores" / f"mapblk_n{n}_f{f}"
            if (sd / "scores.json").exists():
                continue
            rd = Path(a.scratch) / f"ik_mapblk_n{n}_f{f}"
            run(ROOT / "baseline_ik.py", "--labels", lab, "--config", cfg, "--split", au / "split.json", "--fold", f, "--wells", w,
                "--n-real", 16, "--mode", "map", "--cv", "blocks", "--out", rd)
            run(ROOT / "scoring.py", "--labels", lab, "--config", cfg, "--split", au / "split.json", "--fold", f, "--wells", w,
                "--lineament", au / "lineament_map.npy", "--realizations", rd, "--window-only", "--name", "ik_mapblk", "--out", sd)
            for x in rd.glob("real_*.npy"): x.unlink()
            r = json.loads((sd / "scores.json").read_text())["results"]["ik_mapblk"]
            print(f"BENCH32 n{n} f{f}: Brier {r['brier']:.3f} AUC {r['auc']:.3f} joint CRPS {r.get('joint', {}).get('mean_crps', float('nan')):.2f}", flush=True)
    print("BENCH32 DONE", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["inspect", "prepare", "bench"])
    ap.add_argument("h5", nargs="?"); ap.add_argument("out", nargs="?")
    ap.add_argument("--seismic-key"); ap.add_argument("--labels-key"); ap.add_argument("--order", default="il,xl,z")
    ap.add_argument("--unlabelled", type=int, default=None); ap.add_argument("--template", default=str(ROOT / "f3_template.toml"))
    ap.add_argument("--scratch", default="/tmp/pen32"); ap.add_argument("--counts", type=int, nargs="+", default=[5, 15, 40, 300]); ap.add_argument("--folds", type=int, nargs="+", default=[0, 1, 2, 3])
    a = ap.parse_args()
    if a.cmd == "bench":
        a.out = a.h5
    {"inspect": inspect, "prepare": prepare, "bench": bench}[a.cmd](a)
