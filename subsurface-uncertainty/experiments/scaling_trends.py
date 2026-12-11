"""REGISTRY #9: data and compute scaling trend lines, U-Net (unetcf, 1 member) vs block-CV kriging (ik_mapblk).

Inputs
  --krig DIR        folder holding scores/krig_d{25,50,100}_f{0..3}/candidates.csv (experiments/scaling_kriging_wells.py)
  --unet-log FILE   Kaggle/Colab log with "SCALE_JSON <name>=<json>" lines (per-fold P(success) lists, n15 candidate order)
  --unet-dir DIR    or: the unzipped scaling output folder (<name>/scores/<name>_n15_f*/candidates.csv)
  --out DIR

Every point is scored on the same test candidates (all 4 folds pooled). CIs: bootstrap over (fold, block) groups,
paired where two models are compared (same resampled candidates). All registered points are reported, none dropped.
"""
import argparse, csv, json, re
from pathlib import Path
import numpy as np

C, V = 0.4, 1.0   # decision costs as in phase1.toml (cost of a dry well, value of a success), overwritten from scores.json


def read_cands(p, col):
    rows = list(csv.DictReader(open(p)))
    return (np.array([float(r[col]) for r in rows]), np.array([int(float(r["truth"])) for r in rows]),
            np.array([int(r["block"]) for r in rows]), np.array([(int(r["il"]), int(r["xl"])) for r in rows]))


def metrics(p, y):
    from scipy.stats import rankdata
    brier = float(((p - y) ** 2).mean())
    pos = y == 1; n1, n0 = pos.sum(), (~pos).sum()
    auc = float((rankdata(p)[pos].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)) if n1 and n0 else np.nan
    drill = p * V > C
    regret = (float((V * y - C).clip(min=0).sum()) - float((V * y[drill] - C).sum())) / p.size
    return brier, auc, regret


def boot(groups, fn, n=2000, seed=0):
    ug = np.unique(groups); idx = {g: np.nonzero(groups == g)[0] for g in ug}; rng = np.random.default_rng(seed)
    out = [fn(np.concatenate([idx[g] for g in rng.choice(ug, ug.size)])) for _ in range(n)]
    return np.nanpercentile(np.array(out), [2.5, 97.5], axis=0)


def main():
    global C, V
    ap = argparse.ArgumentParser()
    ap.add_argument("--krig", required=True); ap.add_argument("--unet-log"); ap.add_argument("--unet-dir")
    ap.add_argument("--out", required=True); a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    K = Path(a.krig) / "scores"
    sj = json.loads(next(K.glob("krig_d*_f0/scores.json")).read_text()); C, V = float(sj["C"]), float(sj["V"])

    # kriging, per data fraction; also the reference truth/blocks/coordinates for every fold
    krig, ref = {}, {}
    for d in (25, 50, 100):
        if not all((K / f"krig_d{d}_f{f}" / "candidates.csv").exists() for f in range(4)):
            print(f"kriging d{d}: not all folds scored yet, left out"); continue
        ps, ys, gs = [], [], []
        for f in range(4):
            p, y, b, xy = read_cands(K / f"krig_d{d}_f{f}" / "candidates.csv", "ik_mapblk")
            ref.setdefault(f, (y, b, xy))
            assert (ref[f][2] == xy).all(), "candidate order differs between kriging runs"
            ps.append(p); ys.append(y); gs.append(np.array([f"{f}:{x}" for x in b]))
        krig[d] = np.concatenate(ps)
    Y = np.concatenate([ref[f][0] for f in range(4)]); G = np.concatenate([np.array([f"{f}:{x}" for x in ref[f][1]]) for f in range(4)])

    # U-Net scaling points
    unet = {}
    if a.unet_log:
        for line in open(a.unet_log, errors="replace"):
            m = re.search(r"SCALE_JSON (\S+?)=(\{.*\})", line)
            if m:
                d = json.loads(m.group(2)); name = m.group(1)
                unet[name] = {int(k.rsplit("_f", 1)[1]): np.array(v) for k, v in d.items()}
    if a.unet_dir:
        for p in Path(a.unet_dir).rglob("candidates.csv"):
            if "_n15_f" in p.parent.name:
                name = p.parent.name.split("_n15_f")[0]; f = int(p.parent.name.rsplit("_f", 1)[1])
                pv, yv, bv, xy = read_cands(p, name)
                assert (ref[f][2] == xy).all() and (ref[f][0] == yv).all(), f"{p}: candidates differ from kriging's"
                unet.setdefault(name, {})[f] = pv
    rows = []
    def add(model, d, steps, p, kref):
        b, au, rg = metrics(p, Y)
        ci = boot(G, lambda i: metrics(p[i], Y[i]))
        r = {"model": model, "data_pct": d, "steps": steps, "n": int(p.size), "brier": b, "auc": au, "regret": rg,
             "brier_ci": ci[:, 0].tolist(), "auc_ci": ci[:, 1].tolist(), "regret_ci": ci[:, 2].tolist()}
        if kref is not None:
            dd = boot(G, lambda i: np.array(metrics(p[i], Y[i])) - np.array(metrics(kref[i], Y[i])), seed=1)
            r |= {"d_brier_vs_krig": b - metrics(kref, Y)[0], "d_brier_ci": dd[:, 0].tolist(),
                  "d_auc_vs_krig": au - metrics(kref, Y)[1], "d_auc_ci": dd[:, 1].tolist(),
                  "d_regret_vs_krig": rg - metrics(kref, Y)[2], "d_regret_ci": dd[:, 2].tolist()}
        rows.append(r)
    for d in sorted(krig):
        add("kriging (ik_mapblk, grid-20 wells)", d, None, krig[d], None)
    for name, folds in sorted(unet.items()):
        m = re.search(r"_d(\d+)_s(\d+)$", name)
        if not m or sorted(folds) != [0, 1, 2, 3]:
            print("skipping incomplete point", name, sorted(folds)); continue
        d, s = int(m.group(1)), int(m.group(2))
        p = np.concatenate([folds[f] for f in range(4)]); assert p.size == Y.size
        add("U-Net (unetcf, 1 member)", d, s, p, krig.get(d))
    (out / "scaling_trends.json").write_text(json.dumps({"C": C, "V": V, "n_candidates": int(Y.size),
                                                          "base_rate": float(Y.mean()), "rows": rows}, indent=2))
    L = ["| model | data % | steps | Brier [95% CI] | AUC | regret/cand | ΔBrier vs kriging, same data [95% CI] |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        dbr = f"{r['d_brier_vs_krig']:+.3f} [{r['d_brier_ci'][0]:+.3f}, {r['d_brier_ci'][1]:+.3f}]" if "d_brier_vs_krig" in r else "—"
        L.append(f"| {r['model']} | {r['data_pct']} | {r['steps'] or '—'} | {r['brier']:.3f} [{r['brier_ci'][0]:.3f}, {r['brier_ci'][1]:.3f}] "
                 f"| {r['auc']:.3f} | {r['regret']:.3f} | {dbr} |")
    (out / "scaling_trends.md").write_text("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    main()
