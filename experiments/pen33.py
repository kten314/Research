#!/usr/bin/env python3
"""REGISTRY #33: blind evaluation on Penobscot (run once; nothing tuned on Penobscot).

  python experiments/pen33.py b2 PEN_DIR --enc run23/pfn.pt          B2' per-candidate P -> bench/scores/pfn23_n*_f*
  python experiments/pen33.py c1 PEN_DIR --enc run23/pfn.pt --ckpt run26/c.pt --device cuda
                                                                      #26 generator via c26_real.py's registered procedure
                                                                      -> bench/scores/c26_n*_f*
  python experiments/pen33.py gate PEN_DIR                            primary (pooled joint CRPS C1 vs ik_mapblk) + secondaries
PEN_DIR holds pen_labels.npy, pen.toml, audit/ (split.json, lineament_map.npy), bench/ (wells, ik_mapblk scores) from
pen32.py and attributes_ssl/ssl_pc1..8.npy from the #18 recipe.
"""
import argparse, json, shutil, subprocess, sys, tomllib
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))
COUNTS = (5, 15, 40, 300)
A64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"


def dset(pen):
    pen = Path(pen)
    return dict(labels=str(pen / "pen_labels.npy"), config=str(pen / "pen.toml"), split=str(pen / "audit" / "split.json"),
                bench=str(pen / "bench"), lin=str(pen / "audit" / "lineament_map.npy"))


def b2(a):
    """B2' exactly as #23 on the real surveys: #20 inputs (wells' target counts, candidates) + #21 feature coding (z per survey,
    clipped to [-4, 3.875] in steps of 1/8), pfn23.evaluate's forward pass, then scoring.py on a P-only model cache."""
    import torch, pfn23, eval20_inputs
    from parihaka_audit import load_array, to_il_xl_z
    from wells import fold_masks
    D = dset(a.pen); inp = json.loads(eval20_inputs.build(D))
    maps = np.stack([np.load(Path(a.pen) / "attributes_ssl" / f"ssl_pc{k + 1}.npy") for k in range(8)]).astype(np.float64)
    maps = (maps - maps.mean((1, 2), keepdims=True)) / maps.std((1, 2), keepdims=True)
    qz = lambda il, xl: (np.clip(np.round((maps[:, il, xl].T + 4) * 8), 0, 63) / 8 - 4).round(3).tolist()
    inp["feat_wells"] = {k: qz(np.array(v["il"]), np.array(v["xl"])) for k, v in inp["wells"].items()}
    inp["feat_cands"] = {f: qz(np.array(v["c_il"]), np.array(v["c_xl"])) for f, v in inp["folds"].items()}
    model = pfn23.PFN23(); model.load_state_dict(torch.load(a.enc, map_location="cpu")["model"]); model.eval()
    cfg = tomllib.loads(Path(D["config"]).read_text()); dec = cfg["decision"]; split = json.loads(Path(D["split"]).read_text())
    lab = to_il_xl_z(load_array(D["labels"]), cfg["parihaka"]["axis_order"], []); n_il, n_xl, n_z = lab.shape; del lab
    z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z)
    M, H = inp["M"], inp["H"]; t = lambda x: torch.tensor(np.asarray(x), dtype=torch.float32)[None]
    Path("/tmp/empty_real").mkdir(exist_ok=True)
    for key, r in sorted(inp["wells"].items()):
        fo = key.split("_f")[1]; c = inp["folds"][fo]
        with torch.no_grad():
            p = torch.sigmoid(model(t(np.column_stack([r["il"], r["xl"]]) / M), t(np.array(r["cnt"]) / H), t(inp["feat_wells"][key]),
                                    t(np.column_stack([c["c_il"], c["c_xl"]]) / M), t(inp["feat_cands"][fo])))[0].numpy()
        ci, cx = np.array(c["c_il"]), np.array(c["c_xl"]); cache = Path(f"/tmp/pfn23_pen_{key}.npz")
        np.savez(cache, ci=ci, cx=cx, p_model=p.astype(np.float64), mean_res=np.zeros((n_il, n_xl, z1 - z0), np.float16),
                 method="pfn23 (B2'): per-candidate P from wells + #18 features (#33)")
        out = Path(D["bench"]) / "scores" / f"pfn23_{key}"
        rr = subprocess.run([sys.executable, str(ROOT / "scoring.py"), "--labels", D["labels"], "--config", D["config"], "--split", D["split"],
                             "--fold", fo, "--wells", f"{D['bench']}/wells_{key}.npz", "--lineament", D["lin"], "--realizations", "/tmp/empty_real",
                             "--window-only", "--name", "pfn23", "--model-cache", str(cache), "--out", str(out)], capture_output=True, text=True)
        cache.unlink()
        if rr.returncode:
            print(rr.stderr[-3000:]); raise SystemExit(key)
        s = json.loads((out / "scores.json").read_text())["results"]["pfn23"]
        print(f"B2PEN {key}: Brier {s['brier']:.3f} AUC {s['auc']:.3f}", flush=True)
    print("B2PEN DONE", flush=True)


def c1(a):
    """the #26 generator through c26_real.py's registered real evaluation, Penobscot added as a third survey (local mode)."""
    import c26_real
    D = dset(a.pen); c26_real.LOCAL["penobscot"] = {k: D[k] for k in ("labels", "config", "split", "bench")}
    c26_real.FEATS["penobscot"] = str(Path(a.pen) / "attributes_ssl")
    fd = Path(a.pen) / "c26feat"; fd.mkdir(exist_ok=True); (fd / "c26feat_penobscot.txt").write_text(c26_real.pack("penobscot"))
    args = argparse.Namespace(ckpt=a.ckpt, enc=a.enc, feat_dir=str(fd), out=a.c1_out, local="penobscot", n_real=16, counts=list(COUNTS),
                              device=a.device, scratch=a.scratch, tau=1.0, cfg_w=None)
    c26_real.run(args)
    for n in COUNTS:
        for f in range(4):
            src = Path(a.scratch) / f"score_penobscot_n{n}_f{f}"; dst = Path(D["bench"]) / "scores" / f"c26_n{n}_f{f}"
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
    print("C1PEN DONE", flush=True)


def gate(a):
    import gates
    gates.BENCH = {"penobscot": dset(a.pen)["bench"]}
    prim = gates.pool("penobscot", "c26", COUNTS, "ik_mapblk").get("joint")
    lo, hi = prim["delta_crps_ci95"]
    verdict = "CONFIRMED" if hi < 0 else ("REFUTED" if lo > 0 else "INCONCLUSIVE")
    res = {"primary_joint_crps_c1_vs_ik_mapblk_pooled": prim, "verdict": verdict,
           "joint_by_count": {n: gates.pool("penobscot", "c26", (n,), "ik_mapblk").get("joint") for n in COUNTS},
           "b2_vs_ik_mapblk": gates.table("pfn23", "ik_mapblk")["penobscot"], "c1_vs_b2": gates.table("c26", "pfn23")["penobscot"],
           "c1_vs_ik_mapblk": gates.table("c26", "ik_mapblk")["penobscot"]}
    Path(a.pen, "gate33.json").write_text(json.dumps(res, indent=1, default=float))
    gates.show(res) if hasattr(gates, "show") else print(json.dumps(res, indent=1, default=float))
    print("VERDICT33", verdict, f"delta {prim['delta_crps']:+.3f} [{lo:+.3f}, {hi:+.3f}]", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["b2", "c1", "gate"]); ap.add_argument("pen")
    ap.add_argument("--enc", default="run23/pfn.pt"); ap.add_argument("--ckpt", default="run26/c.pt"); ap.add_argument("--device", default="cpu")
    ap.add_argument("--c1-out", default="/tmp/pen_c26out"); ap.add_argument("--scratch", default="/tmp/pen_c26scratch")
    a = ap.parse_args(); {"b2": b2, "c1": c1, "gate": gate}[a.cmd](a)
