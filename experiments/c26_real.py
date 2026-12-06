#!/usr/bin/env python3
"""REGISTRY #26, real evaluation of the C1 generator (implementation fixed before any real result).

  python experiments/c26_real.py pack SURVEY OUT.txt                 (local) the #18 features averaged into the 64 x 64 cells
  python experiments/c26_real.py run --ckpt C.pt --enc ENC.pt --feat-dir DIR --out DIR [--local SURVEY] [--n-real 16]
  python experiments/c26_real.py export --out DIR                    compact result: per-candidate P (1/255) and block volumes

Per run (survey, fold, n wells): benchmark wells -> 64 grid cells (cell = floor(position x 64 / M), M = longer side;
several wells in a cell -> mean net/H); encoder P at cell centres from the wells and cell-mean features; R thickness
realizations from the generator; bilinear upsampling to the trace grid (x H samples); volumes exactly as baseline_ik.py map
mode (reservoir centre depth kriged from wells that have reservoir, block-CV range choice; one interval per column);
scoring.py --realizations --window-only with a model cache, which holds p_model and the block volumes vol_real.
"""
import argparse, hashlib, json, os, subprocess, sys, time, tomllib
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))
A64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
N, K = 64, 8
FEATS = {"parihaka": "/tmp/apf_h20/attributes_ssl", "f3": "/tmp/f3/attributes_ssl"}
LOCAL = {"parihaka": dict(labels="/mnt/user-data/uploads/phase1/data/parihaka_full/parihaka_labels_train.npz", config=str(ROOT / "phase1.toml"),
                          split="/tmp/apf_h20/split.json", bench="/tmp/ikpar_map"),
         "f3": dict(labels="/tmp/f3/f3_labels.npy", config="/tmp/f3/f3.toml", split="/tmp/f3/audit/split.json", bench="/tmp/f3/bench")}


def rect(n_il, n_xl):
    M = max(n_il, n_xl); return M, max(1, int(round(n_il / M * N))), max(1, int(round(n_xl / M * N)))


def cell_of(il, xl, M, ni, nx):
    return np.minimum((np.asarray(il) * N) // M, ni - 1).astype(int), np.minimum((np.asarray(xl) * N) // M, nx - 1).astype(int)


def pack(survey):
    maps = np.stack([np.load(f"{FEATS[survey]}/ssl_pc{k + 1}.npy") for k in range(K)]).astype(np.float64)
    maps = (maps - maps.mean((1, 2), keepdims=True)) / maps.std((1, 2), keepdims=True)
    n_il, n_xl = maps.shape[1:]; M, ni, nx = rect(n_il, n_xl)
    ci, cx = cell_of(np.arange(n_il)[:, None].repeat(n_xl, 1), np.arange(n_xl)[None].repeat(n_il, 0), M, ni, nx)
    lin = (ci * nx + cx).ravel(); cnt = np.bincount(lin, minlength=ni * nx)
    cm = np.stack([np.bincount(lin, m.ravel(), minlength=ni * nx) / np.maximum(cnt, 1) for m in maps])   # (K, ni*nx)
    q = np.clip(np.round((cm.T + 4) * 8), 0, 63).astype(int)                                              # cell-major, K per cell
    return f"{n_il},{n_xl}:" + "".join(A64[x] for x in q.ravel())


def unpack(s):
    head, body = s.strip().split(":"); n_il, n_xl = map(int, head.split(",")); M, ni, nx = rect(n_il, n_xl)
    z = (np.array([A64.index(ch) for ch in body]) / 8 - 4).reshape(ni, nx, K)
    F = np.zeros((K, N, N), np.float32); F[:, :ni, :nx] = z.transpose(2, 0, 1); return n_il, n_xl, F


def kaggle_sets():
    src = Path("/kaggle/working/unetcwf_f3.py").read_text()
    a = src.index("# ---------------------------------------------------------------- locate inputs"); b = src.index("import tomllib", a)
    g = dict(os=os, RESIDUAL_PRIOR=False, CONDITION_ON_WELLS=True, WELL_MATCHED=True, VAL_RULE="fold", DATASET="f3", __name__="prep")
    exec(src[a:b], g); code = g["CODE"]; sys.path.insert(0, str(code))
    return {"parihaka": dict(labels=str(next(Path("/kaggle/input").rglob("parihaka_labels_train.npz"))), config=str(code / "phase1.toml"),
                             split=str(code / "split" / "split.json"), bench=str(code / "wells")),
            "f3": dict(labels=str(g["LABS"]), config=str(g["CFG_PATH"]), split=str(g["SPLIT_PATH"]), bench=str(g["WELLS_DIR"]))}, code


def depth_map(xy, ind, has, zc_w, split, shape, ranges, nugget):
    """the reservoir-centre depth of baseline_ik.py map mode (no attributes, straight-line distance, block-CV range)."""
    import baseline_ik as bk
    n_il, n_xl, nz = shape
    if has.sum() < 3:
        return np.full((n_il, n_xl), np.nanmean(zc_w) if has.any() else nz / 2.0), float(max(ranges))
    folds = bk.block_folds(xy[has], split, (n_il, n_xl))
    (_, a_z), _ = bk.select_rk(xy[has], zc_w[has], {}, [], ranges, nugget, 2, lambda q, f=folds: f)
    ii, xx = np.meshgrid(np.arange(n_il), np.arange(n_xl), indexing="ij"); tg = np.column_stack([ii.ravel(), xx.ravel()]).astype(float)
    beta = bk.drift_fit(np.empty((int(has.sum()), 0)), zc_w[has]); res = zc_w[has] - bk.drift_eval(beta, np.empty((int(has.sum()), 0)))
    return (bk.drift_eval(beta, np.empty((tg.shape[0], 0))) + bk.ok_weights(xy[has], tg, a_z, nugget) @ res).reshape(n_il, n_xl), a_z


def run(a):
    import torch
    from scipy import ndimage
    import c26, pfn23
    dev = a.device; model = c26.UNet(); model.load_state_dict(torch.load(a.ckpt, map_location="cpu")["ema"]); model.eval().to(dev)
    enc = pfn23.PFN23(); enc.load_state_dict(torch.load(a.enc, map_location="cpu")["model"]); enc.eval().to(dev)
    if a.local:
        sets, scoring = {a.local: LOCAL[a.local]}, str(ROOT / "scoring.py")
    else:
        sets, code = kaggle_sets(); scoring = str(ROOT / "scoring.py")       # current scoring.py (joint block metrics); the dataset copy predates them
        sys.path.insert(0, str(ROOT))                                   # current baseline_ik.py (block_folds, select_rk) ahead of the dataset's copy
    from parihaka_audit import load_array, to_il_xl_z
    from scoring import reservoir_lut
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); scratch = Path(a.scratch)
    gi, gj = np.meshgrid(c26.CELL, c26.CELL, indexing="ij")
    q = torch.tensor(np.column_stack([gi.ravel(), gj.ravel()]), dtype=torch.float32, device=dev)[None]
    for survey, D in sets.items():
        n_il_f, n_xl_f, Fm = unpack(Path(a.feat_dir, f"c26feat_{survey}.txt").read_text())
        cfg = tomllib.loads(Path(D["config"]).read_text()); dec = cfg["decision"]; split = json.loads(Path(D["split"]).read_text())
        lab = to_il_xl_z(load_array(D["labels"]), cfg["parihaka"]["axis_order"], []); n_il, n_xl, n_z = lab.shape; lut = reservoir_lut(cfg, lab); del lab
        assert (n_il, n_xl) == (n_il_f, n_xl_f), "feature grid differs from the labels"
        z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z); H = dec["net_thickness_samples"]; nz = z1 - z0
        M, ni, nx = rect(n_il, n_xl); ext = np.array([n_il / M, n_xl / M])
        qf = torch.tensor(Fm.reshape(K, -1).T, device=dev)[None]
        # bilinear upsampling: trace position in cell units, cell centres at (c + 0.5)
        ti = (np.arange(n_il) + 0.5) * N / M - 0.5; tx = (np.arange(n_xl) + 0.5) * N / M - 0.5
        TI, TX = np.meshgrid(ti, tx, indexing="ij"); z = np.arange(nz, dtype=np.float32)[None, None, :]
        for fold in range(4):
            for n in a.counts:
                key = f"{survey}_n{n}_f{fold}"; cache = out / f"{key}.npz"
                if cache.exists():
                    continue
                t0 = time.time(); W = np.load(f"{D['bench']}/wells_n{n}_f{fold}.npz")
                ind = lut[W["facies"][:, z0:z1].astype(np.int64)]; cnt = ind.sum(1).astype(float); has = cnt > 0
                zc_w = np.array([np.nonzero(r)[0].mean() if r.any() else np.nan for r in ind])
                xy = np.column_stack([W["il"], W["xl"]]).astype(float)
                ci, cx = cell_of(W["il"], W["xl"], M, ni, nx); lin = ci * N + cx; u, inv = np.unique(lin, return_inverse=True)
                Tc = np.bincount(inv, cnt / H) / np.bincount(inv); uc = np.column_stack([u // N, u % N])
                wm = np.zeros((N, N), np.uint8); wm[uc[:, 0], uc[:, 1]] = 1; Tw = np.zeros((N, N), np.float32); Tw[uc[:, 0], uc[:, 1]] = Tc
                with torch.no_grad():
                    P = c26.encoder_pmap(enc, torch.tensor(c26.CELL[uc], dtype=torch.float32, device=dev)[None], torch.tensor(Tc, dtype=torch.float32, device=dev)[None],
                                         torch.tensor(Fm[:, uc[:, 0], uc[:, 1]].T, device=dev)[None], q, qf, dev)[0].reshape(N, N).cpu().numpy()
                g = torch.Generator(device=dev).manual_seed(26_000 + 100 * fold + n)
                R = (c26.sample(model, c26.cond_tensor(P, wm, Tw, Fm, ext), a.n_real, dev, gen=g, tau=a.tau) if a.cfg_w is None else
                     __import__('c29').sample_cfg(model, c26.cond_tensor(P, wm, Tw, Fm, ext), a.n_real, dev, gen=g, w=a.cfg_w))          # (R, N, N) in H units
                zc, a_z = depth_map(xy, ind, has, zc_w, split, (n_il, n_xl, nz), [25, 50, 100, 200, 400, 800, 1600, 3200, 6400], 0.05)
                rd = scratch / key; rd.mkdir(parents=True, exist_ok=True)
                for r in range(a.n_real):
                    t = np.clip(ndimage.map_coordinates(R[r], [TI, TX], order=1, mode="nearest") * H, 0, nz)
                    real = (z >= (zc - t / 2)[..., None]) & (z < (zc + t / 2)[..., None])
                    np.save(rd / f"real_{r:03d}.npy", real.astype(np.uint8))
                res = subprocess.run([sys.executable, scoring, "--labels", D["labels"], "--config", D["config"], "--split", D["split"], "--fold", str(fold),
                                      "--wells", f"{D['bench']}/wells_n{n}_f{fold}.npz", "--realizations", str(rd), "--window-only", "--name", "c26",
                                      "--model-cache", str(cache), "--out", str(scratch / f"score_{key}")], capture_output=True, text=True)
                for f in rd.glob("real_*.npy"): f.unlink()
                if res.returncode:
                    print(res.stderr[-3000:], flush=True); raise SystemExit(key)
                np.savez(out / f"{key}_maps.npz", P=P.astype(np.float16), R=R[:4].astype(np.float16), wm=wm, zc_range=a_z)
                sj = json.loads((scratch / f"score_{key}" / "scores.json").read_text())["results"]["c26"]
                print(f"C26 {key}: Brier {sj['brier']:.3f} joint crps {sj.get('joint', {}).get('mean_crps', float('nan')):.2f} "
                      f"cov80 {sj.get('joint', {}).get('coverage_80', float('nan')):.2f} ({time.time() - t0:.0f} s)", flush=True)


def export(a):
    out = Path(a.out); ex = {}
    for f in sorted(out.glob("*_n*_f*.npz")):
        if f.name.endswith("_maps.npz"):
            continue
        Z = np.load(f)
        ex[f.stem] = {"n": int(Z["ci"].size), "il0": int(Z["ci"][0]), "xl0": int(Z["cx"][0]),
                      "p8": "".join(f"{int(round(255 * float(p))):02x}" for p in Z["p_model"]),
                      "vol": [[round(float(v), 3) for v in row] for row in np.asarray(Z["vol_real"])]}
    s = json.dumps(ex, separators=(",", ":")); Path(out, "export26.json").write_text(s)
    print("EXPORT26", len(ex), "runs", len(s), "chars", hashlib.md5(s.encode()).hexdigest()[:12], flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "pack":
        s = pack(sys.argv[2]); open(sys.argv[3], "w").write(s); print("C26FEAT", sys.argv[2], len(s), hashlib.md5(s.encode()).hexdigest()[:12]); raise SystemExit
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["run", "export"]); ap.add_argument("--ckpt"); ap.add_argument("--enc")
    ap.add_argument("--feat-dir", default="."); ap.add_argument("--out", required=True); ap.add_argument("--local"); ap.add_argument("--n-real", type=int, default=16)
    ap.add_argument("--counts", type=int, nargs="+", default=[5, 15, 40, 300]); ap.add_argument("--device", default="cpu")
    ap.add_argument("--scratch", default="/tmp/c26scratch"); ap.add_argument("--tau", type=float, default=1.0); ap.add_argument("--cfg-w", type=float, default=None)
    a = ap.parse_args(); {"run": run, "export": export}[a.cmd](a)
