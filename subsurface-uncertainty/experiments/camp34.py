#!/usr/bin/env python3
"""REGISTRY #34 (local half): campaign wells -> ik_mapblk (16 realizations, block CV) -> scores; then B2' inputs.

  python experiments/camp34.py wells   SURVEY          campaign wells 5/15/40/300 x 4 folds into /tmp/camp34/SURVEY + summary
  python experiments/camp34.py kriging SURVEY          ik_mapblk + scoring for every run (skips finished runs)
  python experiments/camp34.py inputs  SURVEY          eval20-style inputs + #21 feature string for the Kaggle B2' pass
  python experiments/camp34.py score   SURVEY P.json   score B2' P (decoded export) on the campaign runs -> scores/pfn23_*
SURVEY = parihaka | f3 (local paths as eval20_inputs.LOCAL).
"""
import hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))
import eval20_inputs, eval21_inputs
COUNTS = (5, 15, 40, 300); PY = sys.executable


def D(s):
    d = dict(eval20_inputs.LOCAL[s]); d["bench"] = f"/tmp/camp34/{s}"
    d["lin"] = str(Path(d["split"]).parent / "lineament_map.npy"); return d


def run(*args):
    r = subprocess.run([PY, *map(str, args)], capture_output=True, text=True, cwd=str(ROOT))
    if r.returncode:
        print(r.stdout[-1500:], r.stderr[-3000:], flush=True); raise SystemExit(f"failed: {args[:2]}")
    return r.stdout


def wells(s):
    d = D(s); b = Path(d["bench"]); b.mkdir(parents=True, exist_ok=True); summ = {}
    from parihaka_audit import load_array, to_il_xl_z
    import tomllib
    from scoring import reservoir_lut
    cfg = tomllib.loads(Path(d["config"]).read_text()); lab = to_il_xl_z(load_array(d["labels"]), cfg["parihaka"]["axis_order"], [])
    z0, z1 = cfg["decision"]["eval_window_samples"]; z1 = lab.shape[2] if z1 == -1 else z1; H = cfg["decision"]["net_thickness_samples"]
    lut = reservoir_lut(cfg, lab)
    def stats(f):
        W = np.load(f); ii, xx = W["il"], W["xl"]
        hits = np.array([int(lut[np.asarray(lab[i, j, z0:z1]).astype(np.int64)].sum()) >= H for i, j in zip(ii, xx)])
        P = np.column_stack([ii, xx]).astype(float); dd = np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1)); np.fill_diagonal(dd, np.inf)
        return {"success_share": float(hits.mean()), "median_nn_traces": float(np.median(dd.min(1)))}
    for n in COUNTS:
        for f in range(4):
            w = b / f"wells_n{n}_f{f}.npz"
            if not w.exists():
                print(run(ROOT / "wells.py", "--labels", d["labels"], "--config", d["config"], "--split", d["split"], "--fold", f, "--n", n,
                          "--mode", "campaign", "--out", w).strip().splitlines()[0], flush=True)
            summ[f"n{n}_f{f}"] = {"campaign": stats(w), "random": stats(Path(eval20_inputs.LOCAL[s]["bench"]) / f"wells_n{n}_f{f}.npz"),
                                  "md5": hashlib.md5(w.read_bytes()).hexdigest()[:12]}
    (b / "wells_summary.json").write_text(json.dumps(summ, indent=1)); print(json.dumps(summ)[:3000])


def kriging(s):
    d = D(s); b = Path(d["bench"])
    for n in COUNTS:
        for f in range(4):
            sd = b / "scores" / f"mapblk_n{n}_f{f}"
            if (sd / "scores.json").exists():
                continue
            w = b / f"wells_n{n}_f{f}.npz"; rd = Path(f"/tmp/camp34_real/{s}_n{n}_f{f}")
            run(ROOT / "baseline_ik.py", "--labels", d["labels"], "--config", d["config"], "--split", d["split"], "--fold", f, "--wells", w,
                "--n-real", 16, "--mode", "map", "--cv", "blocks", "--out", rd)
            run(ROOT / "scoring.py", "--labels", d["labels"], "--config", d["config"], "--split", d["split"], "--fold", f, "--wells", w,
                "--lineament", d["lin"], "--realizations", rd, "--window-only", "--name", "ik_mapblk", "--out", sd)
            for x in rd.glob("real_*.npy"): x.unlink()
            r = json.loads((sd / "scores.json").read_text())["results"]["ik_mapblk"]
            print(f"KRIG34 {s} n{n} f{f}: Brier {r['brier']:.3f} AUC {r['auc']:.3f}", flush=True)
    print("KRIG34 DONE", s, flush=True)


def inputs(s):
    d = D(s); e = eval20_inputs.build(d); out = Path(f"/tmp/camp34/{s}_eval20.json"); out.write_text(e)
    ej = json.loads(e); P = np.array(eval21_inputs.points(ej))
    maps = np.stack([np.load(f"{eval21_inputs.FEATS[s]}/ssl_pc{k + 1}.npy") for k in range(eval21_inputs.K)]).astype(np.float64)
    maps = (maps - maps.mean((1, 2), keepdims=True)) / maps.std((1, 2), keepdims=True)
    q = np.clip(np.round((maps[:, P[:, 0], P[:, 1]].T + 4) * 8), 0, 63).astype(int)
    fs = "".join(eval21_inputs.A[x] for x in q.ravel()); Path(f"/tmp/camp34/{s}_feat.txt").write_text(fs)
    full = eval21_inputs.build(ej, fs); Path(f"/tmp/camp34/{s}_eval21.json").write_text(full)
    print("INPUTS34", s, len(e), hashlib.md5(e.encode()).hexdigest()[:12], "feat", len(fs), hashlib.md5(fs.encode()).hexdigest()[:12],
          "full", len(full), hashlib.md5(full.encode()).hexdigest()[:12], flush=True)


def score(s, exp_path):
    """B2' P (decode20 output) -> scoring.py on a P-only model cache, exactly as #23 (unet_score_local.py), campaign wells."""
    import tomllib
    from parihaka_audit import load_array, to_il_xl_z
    from wells import fold_masks
    d = D(s); runs = json.load(open(exp_path))
    cfg = tomllib.loads(Path(d["config"]).read_text()); dec = cfg["decision"]; split = json.loads(Path(d["split"]).read_text())
    lab = to_il_xl_z(load_array(d["labels"]), cfg["parihaka"]["axis_order"], []); n_il, n_xl, n_z = lab.shape; del lab
    z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z)
    sp = dec["candidate_spacing_traces"]; lat = np.zeros((n_il, n_xl), bool); lat[sp // 2::sp, sp // 2::sp] = True
    Path("/tmp/empty_real").mkdir(exist_ok=True)
    for name, rec in sorted(runs.items()):
        tag, fold = name.split("_")[-2], int(name.split("_")[-1][1:])
        test, _ = fold_masks(split, fold, (n_il, n_xl)); ci, cx = np.nonzero(lat & test)
        assert len(ci) == rec["n"] and ci[0] == rec["il0"] and cx[0] == rec["xl0"], f"{name}: candidates differ"
        out = Path(d["bench"]) / "scores" / f"pfn23_{tag}_f{fold}"; cache = Path(f"/tmp/camp34_cache_{s}_{tag}_{fold}.npz")
        np.savez(cache, ci=ci, cx=cx, p_model=np.array(rec["p"]), mean_res=np.zeros((n_il, n_xl, z1 - z0), np.float16),
                 method="pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally")
        r = subprocess.run([PY, str(ROOT / "scoring.py"), "--labels", d["labels"], "--config", d["config"], "--split", d["split"],
                            "--fold", str(fold), "--wells", f"{d['bench']}/wells_{tag}_f{fold}.npz", "--lineament", d["lin"],
                            "--realizations", "/tmp/empty_real", "--window-only", "--name", "pfn23", "--model-cache", str(cache), "--out", str(out)],
                           capture_output=True, text=True)
        cache.unlink()
        if r.returncode:
            print(r.stderr[-3000:]); raise SystemExit(name)
        sj = json.loads((out / "scores.json").read_text()); sj["results"]["pfn23"].pop("voxel", None); (out / "scores.json").write_text(json.dumps(sj, indent=1))
        print(f"SCORE34 {s} {tag} f{fold}: Brier {sj['results']['pfn23']['brier']:.3f} AUC {sj['results']['pfn23']['auc']:.3f}", flush=True)


def gate(_=None):
    """Registered #34 test + comparisons with #23's random-well results (all by gates.py / pool_scores.py paired block bootstrap)."""
    import gates
    rnd = dict(gates.BENCH); camp = {k: f"/tmp/camp34/{k}" for k in rnd}
    gates.BENCH = camp; c = gates.table("pfn23", "ik_mapblk")
    gates.BENCH = rnd; r = gates.table("pfn23", "ik_mapblk")
    # each method, campaign minus random wells (same candidates and folds; paired by block)
    shift = {}
    for m, d in (("pfn23", "pfn23"), ("ik_mapblk", "mapblk")):
        shift[m] = {}
        for sv in rnd:
            shift[m][sv] = {}
            for n in COUNTS:
                out = Path(f"/tmp/gates34/{sv}_{m}_n{n}")
                cmd = [PY, str(ROOT / "pool_scores.py"), "--runs", *[f"{camp[sv]}/scores/{d}_n{n}_f{f}" for f in range(4)], "--model", m, "--out", str(out),
                       "--ref-runs", *[f"{rnd[sv]}/scores/{d}_n{n}_f{f}" for f in range(4)], "--ref-model", m]
                rr = subprocess.run(cmd, capture_output=True, text=True)
                if rr.returncode:
                    raise SystemExit(rr.stderr[-2000:])
                pv = json.loads((out / "pooled.json").read_text())["paired_vs_reference"]
                shift[m][sv][n] = {"delta": pv["delta_brier"], "ci": pv["delta_brier_ci95"]}
    f3_better = sum(c["f3"][n]["sig_better"] for n in COUNTS); par_worse = sum(c["parihaka"][n]["sig_worse"] for n in COUNTS)
    res = {"campaign_pfn23_vs_ik": c, "random_pfn23_vs_ik_23": r, "campaign_minus_random": shift,
           "hypothesis": {"f3_sig_better_cells": f3_better, "parihaka_sig_worse_cells": par_worse,
                          "supported": bool(f3_better >= 3 and par_worse == 0)}}
    Path("/tmp/camp34/gate34.json").write_text(json.dumps(res, indent=1))
    for sv in rnd:
        for n in COUNTS:
            a, b = c[sv][n], r[sv][n]
            print(f"GATE34 {sv} n{n}: campaign B2' {a['brier']:.3f} ik {a['ref_brier']:.3f} d {a['delta']:+.3f} [{a['ci'][0]:+.3f}, {a['ci'][1]:+.3f}]"
                  f" | random d {b['delta']:+.3f} [{b['ci'][0]:+.3f}, {b['ci'][1]:+.3f}]"
                  f" | shift B2' {shift['pfn23'][sv][n]['delta']:+.3f} ik {shift['ik_mapblk'][sv][n]['delta']:+.3f}", flush=True)
    print("HYP34", json.dumps(res["hypothesis"]), flush=True)


if __name__ == "__main__":
    {"wells": wells, "kriging": kriging, "inputs": inputs, "score": score, "gate": gate}[sys.argv[1]](*sys.argv[2:])
