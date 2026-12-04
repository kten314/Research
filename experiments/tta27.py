#!/usr/bin/env python3
"""REGISTRY #27: test-time adaptation of the B2' encoder from the survey's own wells (block cross-validation).

  python experiments/tta27.py run --enc ENC.pt --out DIR [--local SURVEY]     S and R predictions + B2' block-CV P at wells
  python experiments/tta27.py lines DIR/res27.json                            (Kaggle) checksummed transfer lines 'T<i> md5 chunk'
  python experiments/tta27.py unpack LINES.txt OUTDIR                         (local) exports for unet_score_local.py + well P for K
  python experiments/tta27.py k OUTDIR                                        (local) K: stack with ik_mapblk, weight by block-CV
  python experiments/tta27.py d1                                              (local) D1 reliability diagnostic

Only the wells of each run are used to choose s, (a, b) and w; candidate labels are never read here except by d1.
"""
import base64, hashlib, json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))
SCALES = (1.0, 0.79, 0.63, 0.5)
SHAPE = {"parihaka": (782, 590), "f3": (601, 901)}               # (n_il, n_xl), as the #26 feature headers
PEN = 2.0


def logit(p):
    p = np.clip(p, 1e-4, 1 - 1e-4); return np.log(p / (1 - p))


def platt(p, y):
    """(a, b) minimising summed log loss + PEN * ((a-1)^2 + b^2); identity with < 3 pairs."""
    from scipy.optimize import minimize
    if len(p) < 3:
        return 1.0, 0.0
    z = logit(np.asarray(p)); y = np.asarray(y, float)
    def f(v):
        a, b = v; q = 1 / (1 + np.exp(-(a * z + b))); q = np.clip(q, 1e-9, 1 - 1e-9)
        return -(y * np.log(q) + (1 - y) * np.log(1 - q)).sum() + PEN * ((a - 1) ** 2 + b ** 2)
    r = minimize(f, [1.0, 0.0], method="L-BFGS-B"); return float(r.x[0]), float(r.x[1])


def apply(p, a, b):
    return 1 / (1 + np.exp(-(a * logit(p) + b)))


def run(a):
    import torch, pfn23
    torch.set_num_threads(2)
    m = pfn23.PFN23(); m.load_state_dict(torch.load(a.enc, map_location="cpu")["model"]); m.eval()
    if a.local:
        from c26_real import LOCAL; splits = {a.local: LOCAL[a.local]["split"]}; inp_dir = Path("/tmp/pfn20")
    else:
        from c26_real import kaggle_sets; S, _ = kaggle_sets(); splits = {k: v["split"] for k, v in S.items()}; inp_dir = Path(".")
        sys.path.insert(0, str(ROOT))                                   # current baseline_ik.py (block_folds) ahead of the dataset's copy
    import baseline_ik as bk
    t = lambda x: torch.tensor(np.asarray(x), dtype=torch.float32)[None]
    res = {}
    for survey, sp in splits.items():
        inp = json.load(open(inp_dir / f"eval21_{survey}.json")); split = json.load(open(sp)); M, H = inp["M"], inp["H"]; n_il, n_xl = SHAPE[survey]
        cen = np.array([(n_il - 1) / 2 / M, (n_xl - 1) / 2 / M])
        for key in sorted(inp["wells"]):
            r = inp["wells"][key]; fo = key.split("_f")[1]; c = inp["folds"][fo]
            il, xl, cnt = np.array(r["il"]), np.array(r["xl"]), np.array(r["cnt"], float)
            pos = np.column_stack([il, xl]) / M; net = cnt / H; y = (cnt >= H).astype(float); wf = np.array(inp["feat_wells"][key], float)
            cpos = np.column_stack([c["c_il"], c["c_xl"]]) / M; cf = np.array(inp["feat_cands"][fo], float)
            folds = bk.block_folds(np.column_stack([il, xl]).astype(float), split, (n_il, n_xl))
            sc = lambda P, s: cen + s * (P - cen)

            def pred(ctx, qpos, qf, s):
                with torch.no_grad():
                    return torch.sigmoid(m(t(sc(pos[ctx], s)), t(net[ctx]), t(wf[ctx]), t(sc(qpos, s)), t(qf)))[0].numpy().astype(float)
            cv = {}
            for s in SCALES:
                pp, yy, idx = [], [], []
                for ho, tr in folds:
                    if len(tr) == 0 or len(ho) == 0:
                        continue
                    pp.append(pred(tr, pos[ho], wf[ho], s)); yy.append(y[ho]); idx.append(ho)
                cv[s] = (np.concatenate(pp), np.concatenate(yy), np.concatenate(idx)) if pp else (np.zeros(0), np.zeros(0), np.zeros(0, int))
            br = {s: float(((cv[s][0] - cv[s][1]) ** 2).mean()) if len(cv[s][0]) else None for s in SCALES}
            s_star = 1.0
            if br[1.0] is not None:
                best = br[1.0]
                for s in SCALES[1:]:
                    if br[s] < best - 1e-9: best, s_star = br[s], s
            aS, bS = platt(cv[s_star][0], cv[s_star][1]); aR, bR = platt(cv[1.0][0], cv[1.0][1])
            all_ = np.arange(len(il))
            pS = apply(pred(all_, cpos, cf, s_star), aS, bS); pR = apply(pred(all_, cpos, cf, 1.0), aR, bR)
            pw = np.full(len(il), np.nan); pw[cv[1.0][2]] = cv[1.0][0]
            res[f"{survey}_{key}"] = {"n": len(c["c_il"]), "il0": c["c_il"][0], "xl0": c["c_xl"][0], "s": s_star, "aS": aS, "bS": bS, "aR": aR, "bR": bR,
                                      "npairs": int(len(cv[1.0][0])), "cv": [br[s] for s in SCALES], "pS": pS.tolist(), "pR": pR.tolist(), "pw": pw.tolist()}
            print(f"T27 {survey}_{key}: s {s_star} a {aS:.2f} b {bS:.2f} pairs {len(cv[1.0][0])} cv " +
                  " ".join("-" if v is None else f"{v:.4f}" for v in res[f'{survey}_{key}']['cv']), flush=True)
    Path(a.out).mkdir(parents=True, exist_ok=True); json.dump(res, open(Path(a.out) / "res27.json", "w"))
    print("T27 wrote", len(res), "runs", flush=True)


def lines(path, width=1000):
    e = json.load(open(path)); keys = sorted(e); head, body = [], b""
    for k in keys:
        r = e[k]; head.append([k, r["n"], r["il0"], r["xl0"], r["s"], round(r["aS"], 4), round(r["bS"], 4), round(r["aR"], 4), round(r["bR"], 4),
                               r["npairs"], [None if v is None else round(v, 5) for v in r["cv"]], len(r["pw"])])
        q = lambda v: np.round(np.asarray(v) * 254).astype(np.uint8).tobytes()
        pw = np.asarray(r["pw"], float); bw = np.where(np.isnan(pw), 255, np.round(np.nan_to_num(pw) * 254)).astype(np.uint8).tobytes()
        body += q(r["pS"]) + q(r["pR"]) + bw
    h = json.dumps(head, separators=(",", ":")).encode(); s = base64.b64encode(len(h).to_bytes(4, "little") + h + body).decode()
    return [f"T{i} {hashlib.md5(s[j:j + width].encode()).hexdigest()[:8]} {s[j:j + width]}" for i, j in enumerate(range(0, len(s), width))]


def unpack(lines_p, outdir):
    ch = {}
    for l in open(lines_p):
        if l.strip():
            tag, md5, c = l.split(); assert hashlib.md5(c.encode()).hexdigest()[:8] == md5, f"{tag}: checksum mismatch"; ch[int(tag[1:])] = c
    assert sorted(ch) == list(range(len(ch))), "missing lines"
    d = base64.b64decode("".join(ch[i] for i in range(len(ch)))); L = int.from_bytes(d[:4], "little"); head = json.loads(d[4:4 + L]); k = 4 + L
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True); ex = {"S": {}, "R": {}}; meta = {}
    for key, n, il0, xl0, s, aS, bS, aR, bR, npairs, cv, nw in head:
        pS = np.frombuffer(d[k:k + n], np.uint8) / 254; k += n; pR = np.frombuffer(d[k:k + n], np.uint8) / 254; k += n
        bw = np.frombuffer(d[k:k + nw], np.uint8); k += nw; pw = np.where(bw == 255, np.nan, bw / 254)
        survey, rest = key.split("_", 1)
        for v, p in (("S", pS), ("R", pR)):
            ex[v].setdefault(survey, {})[f"tta27{v.lower()}_{rest}"] = {"n": n, "il0": il0, "xl0": xl0, "p": p.round(5).tolist()}
        meta[key] = {"s": s, "aS": aS, "bS": bS, "aR": aR, "bR": bR, "npairs": npairs, "cv": cv, "pw": [None if np.isnan(v) else round(float(v), 4) for v in pw]}
    assert k == len(d)
    for v in ex:
        for survey, e in ex[v].items():
            json.dump(e, open(out / f"export27{v.lower()}_{survey}.json", "w"))
    json.dump(meta, open(out / "meta27.json", "w")); print("unpacked", len(meta), "runs")


def k_stack(outdir):
    """K: w * P_B2' + (1 - w) * P_ik; w by block-CV Brier at the wells (kriging side: P(T >= H) from block-CV thickness kriging)."""
    import pandas as pd, tomllib, baseline_ik as bk
    from scipy.stats import norm
    from c26_real import LOCAL
    meta = json.load(open(Path(outdir) / "meta27.json")); res = {}
    for survey in ("parihaka", "f3"):
        D = LOCAL[survey]; split = json.load(open(D["split"])); n_il, n_xl = SHAPE[survey]
        cfg = tomllib.loads(Path(D["config"]).read_text()); H = cfg["decision"]["net_thickness_samples"]
        inp = json.load(open(f"/tmp/pfn20/eval21_{survey}.json"))
        for key in sorted(inp["wells"]):
            r = inp["wells"][key]; n, f = key.split("_f")[0][1:], key.split("_f")[1]
            il, xl, cnt = np.array(r["il"]), np.array(r["xl"]), np.array(r["cnt"], float); xy = np.column_stack([il, xl]).astype(float); y = (cnt >= H).astype(float)
            rng_t = json.load(open(f"{D['bench']}/ik_mapblk_n{n}_f{f}/meta.json"))["range_thickness"]
            pk = np.full(len(il), np.nan)
            for ho, tr in bk.block_folds(xy, split, (n_il, n_xl)):
                if len(tr) < 2 or len(ho) == 0:
                    continue
                mu = bk.ok_weights(xy[tr], xy[ho], rng_t, 0.05) @ cnt[tr]
                sd = np.sqrt(np.maximum(bk.ok_variance(xy[tr], xy[ho], rng_t, 0.05, float(cnt[tr].var()) or 1.0), 1e-9))
                pk[ho] = 1 - norm.cdf((H - mu) / sd)
            pb = np.array([np.nan if v is None else v for v in meta[f"{survey}_{key}"]["pw"]], float)
            ok = ~np.isnan(pb) & ~np.isnan(pk); best_w = 1.0
            if ok.sum() >= 1:
                sc = {w: float(((w * pb[ok] + (1 - w) * pk[ok] - y[ok]) ** 2).mean()) for w in np.round(np.arange(0, 1.01, 0.1), 1)}
                best_w = min(sc, key=lambda w: (round(sc[w], 9), -w))
            a = pd.read_csv(f"{D['bench']}/scores/pfn23_n{n}_f{f}/candidates.csv"); b = pd.read_csv(f"{D['bench']}/scores/mapblk_n{n}_f{f}/candidates.csv")
            mm = a[["il", "xl", "pfn23"]].merge(b[["il", "xl", "ik_mapblk"]], on=["il", "xl"], how="left")
            assert mm.ik_mapblk.notna().all() and len(mm) == len(a)
            res.setdefault(survey, {})[f"tta27k_{key}"] = {"n": int(len(mm)), "il0": int(mm.il.iloc[0]), "xl0": int(mm.xl.iloc[0]), "w": best_w, "n_cv": int(ok.sum()),
                                                           "p": (best_w * mm.pfn23 + (1 - best_w) * mm.ik_mapblk).round(5).tolist()}
            print(f"K27 {survey}_{key}: w {best_w} ({int(ok.sum())} block-CV wells)")
    for survey, e in res.items():
        json.dump(e, open(Path(outdir) / f"export27k_{survey}.json", "w"))


def d1():
    import pandas as pd
    from c26_real import LOCAL
    out = {}
    for survey in ("parihaka", "f3"):
        for n in (40, 300):
            fr = []
            for f in range(4):
                a = pd.read_csv(f"{LOCAL[survey]['bench']}/scores/pfn23_n{n}_f{f}/candidates.csv"); b = pd.read_csv(f"{LOCAL[survey]['bench']}/scores/mapblk_n{n}_f{f}/candidates.csv")
                fr.append(a[["il", "xl", "truth", "pfn23"]].merge(b[["il", "xl", "ik_mapblk"]], on=["il", "xl"]))
            m = pd.concat(fr); r = {}
            for col in ("pfn23", "ik_mapblk"):
                q = pd.qcut(m[col].rank(method="first"), 10, labels=False)
                g = m.groupby(q).agg(p=(col, "mean"), obs=("truth", "mean"), n=("truth", "size"))
                r[col] = {"bins": [[round(x.p, 3), round(x.obs, 3), int(x.n)] for x in g.itertuples()],
                          "mean_p_success": round(float(m[m.truth == 1][col].mean()), 3), "mean_p_failure": round(float(m[m.truth == 0][col].mean()), 3)}
            out[f"{survey}_n{n}"] = r
            print(survey, n, {c: (r[c]["mean_p_success"], r[c]["mean_p_failure"]) for c in r})
            for c in r:
                print("   ", c, "bins (mean P, observed, n):", r[c]["bins"])
    return out


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "run":
        import argparse
        ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--enc", required=True); ap.add_argument("--out", required=True); ap.add_argument("--local")
        run(ap.parse_args())
    elif cmd == "lines":
        L = lines(sys.argv[2]); print("\n".join("TT27 " + l for l in L)); print("NLINES27", len(L))
    elif cmd == "unpack":
        unpack(sys.argv[2], sys.argv[3])
    elif cmd == "k":
        k_stack(sys.argv[2])
    elif cmd == "d1":
        r = d1(); Path("/tmp/tta27").mkdir(exist_ok=True); json.dump(r, open("/tmp/tta27/d1.json", "w"), indent=1)
