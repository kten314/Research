#!/usr/bin/env python3
"""REGISTRY #19: well-conditioned head trained across many tasks (simulator v3 and/or another real survey).

  python np19.py labels                                   # real-survey label maps (benchmark rule) for cross-survey tasks
  python np19.py train --arm a|a_pure|a_planted|b_f3|b_parihaka [--init CKPT --steps 1000] --out runs/np19/ARM
  python np19.py eval  --ckpt runs/np19/ARM/head.pt --survey parihaka|f3 --out EXPORT.json
"""
import argparse, glob, json, sys, time, tomllib
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT))

SIM = Path("/tmp/sim3")
H = 20
# ---- frozen settings (REGISTRY #19) ----
LR, STEPS, TASKS, SEED, NQ, CROP = 1e-3, 6000, 8, 0, 256, 128
REAL = {"parihaka": dict(labels="/mnt/user-data/uploads/phase1/data/parihaka_full/parihaka_labels_train.npz", config=ROOT / "phase1.toml",
                         split="/tmp/apf_h20/split.json", bench="/tmp/ikpar_map", zlen=280),
        "f3": dict(labels="/tmp/f3/f3_labels.npy", config="/tmp/f3/f3.toml", split="/tmp/f3/audit/split.json", bench="/tmp/f3/bench", zlen=255)}


# ------------------------------------------------------------------ data
class Survey:
    """features (il, xl, 64) + label maps; tasks are drawn from it (whole survey or random crops)."""
    def __init__(self, feat, success, net, centre, zlen):
        self.f, self.s, self.n, self.c, self.zlen = feat, success, net, centre, zlen


def load_sim(kind, split):
    files = sorted(glob.glob(str(SIM / f"{kind}_*.npz")))
    files = [f for f in files if (int(Path(f).stem.split("_")[1]) >= 200) == (split == "val")]
    out = []
    for f in files:
        d = np.load(f); out.append(Survey(d["feat"], d["success"], d["net"], d["centre"], 256))
    return out


def real_labels(name):
    from parihaka_audit import load_array, to_il_xl_z
    from scoring import reservoir_lut, success_counts
    D = REAL[name]; cfg = tomllib.loads(Path(D["config"]).read_text()); dec = cfg["decision"]
    lab = to_il_xl_z(load_array(D["labels"]), cfg["parihaka"]["axis_order"], [])
    z0, z1 = dec["eval_window_samples"]; z1 = lab.shape[2] if z1 == -1 else min(z1, lab.shape[2])
    res = reservoir_lut(cfg, lab)[np.asarray(lab[:, :, z0:z1]).astype(np.int64)].astype(bool); del lab
    cnt = success_counts(res, dec["net_thickness_samples"], dec["min_footprint_traces"])
    net = res.sum(2); zz = np.arange(res.shape[2])[None, None, :]
    cen = np.where(net > 0, (res * zz).sum(2) / np.maximum(net, 1), -1)
    np.savez(SIM / f"real_{name}_labels.npz", success=cnt >= dec["net_thickness_samples"], net=net.astype(np.int16), centre=cen.astype(np.float32))


def val_strip(succ):
    """held-out strip of the TRAINING survey: of its ten 20% strips (5 per axis), the one whose success rate is closest to its mean."""
    n_il, n_xl = succ.shape; cands = {}
    for k in range(5):
        i0, i1 = int(k * 0.2 * n_il), int((k + 1) * 0.2 * n_il); x0, x1 = int(k * 0.2 * n_xl), int((k + 1) * 0.2 * n_xl)
        cands[f"il{k}"] = (slice(i0, i1), slice(None)); cands[f"xl{k}"] = (slice(None), slice(x0, x1))
    return min(cands.items(), key=lambda kv: abs(succ[kv[1]].mean() - succ.mean()))


def load_real(name, part="all"):
    f = np.load(SIM / f"real_{name}_feat64.npy"); L = np.load(SIM / f"real_{name}_labels.npz")
    S = Survey(f, L["success"], L["net"], L["centre"], REAL[name]["zlen"])
    if part == "all":
        return S
    key, sl = val_strip(L["success"])
    if part == "val":
        return Survey(f[sl], L["success"][sl], L["net"][sl], L["centre"][sl], REAL[name]["zlen"])
    S.excl = np.zeros(L["success"].shape, bool); S.excl[sl] = True      # training: wells and queries never inside the held-out strip
    return S


def well_tokens(S, il, xl):
    net = S.n[il, xl].astype(np.float32); c = S.c[il, xl]
    return np.stack([np.clip(net / H, 0, 3), (net >= H).astype(np.float32), np.where(c >= 0, c / S.zlen, 0), (net > 0).astype(np.float32)], -1)


def sample_task(rng, S, crop=True):
    S0 = S; n_il, n_xl = S.s.shape
    if crop and (n_il > CROP or n_xl > CROP):
        ci, cx = min(CROP, n_il), min(CROP, n_xl)
        i0, j0 = rng.integers(0, n_il - ci + 1), rng.integers(0, n_xl - cx + 1); sl = (slice(i0, i0 + ci), slice(j0, j0 + cx))
        ex = getattr(S, "excl", None); S = Survey(S.f[sl], S.s[sl], S.n[sl], S.c[sl], S.zlen); n_il, n_xl = ci, cx
        if ex is not None:
            S.excl = ex[sl]
    nw = int(np.exp(rng.uniform(np.log(3), np.log(60))))
    ok = ~S.excl.ravel() if getattr(S, "excl", None) is not None else np.ones(n_il * n_xl, bool)
    if ok.sum() < nw + NQ:                                 # crop fell (almost) inside the held-out strip: draw again
        return sample_task(rng, S0, crop)
    if rng.random() < 0.5:
        flat = rng.choice(np.nonzero(ok)[0], nw, replace=False)
    else:                                                  # clustered toward thick target
        w = (S.n.astype(float) + 1).ravel() * ok; w /= w.sum(); cen = rng.choice(n_il * n_xl, rng.integers(1, 4), p=w)
        sd = rng.uniform(5, 25); pts = set()
        while len(pts) < nw:
            c0 = cen[rng.integers(len(cen))]; i = int(np.clip(c0 // n_xl + rng.normal(0, sd), 0, n_il - 1)); j = int(np.clip(c0 % n_xl + rng.normal(0, sd), 0, n_xl - 1))
            if ok[i * n_xl + j]:
                pts.add(i * n_xl + j)
        flat = np.array(sorted(pts))
    wi, wx = flat // n_xl, flat % n_xl
    q = rng.choice(np.setdiff1d(np.nonzero(ok)[0], flat), NQ, replace=False); qi, qx = q // n_xl, q % n_xl
    return make_inputs(S, wi, wx, qi, qx, n_il * n_xl) | {"y": S.s[qi, qx].astype(np.float32)}


def make_inputs(S, wi, wx, qi, qx, area):
    sp = np.sqrt(area / len(wi))
    rel = np.stack([(qi[:, None] - wi[None]) / sp, (qx[:, None] - wx[None]) / sp], -1).astype(np.float32)
    return {"qf": S.f[qi, qx].astype(np.float32), "wf": S.f[wi, wx].astype(np.float32), "wy": well_tokens(S, wi, wx), "rel": rel}


def collate(tasks):
    W = max(t["wf"].shape[0] for t in tasks); B, Q = len(tasks), tasks[0]["qf"].shape[0]
    out = {"qf": torch.tensor(np.stack([t["qf"] for t in tasks])), "y": torch.tensor(np.stack([t["y"] for t in tasks])) if "y" in tasks[0] else None,
           "wf": torch.zeros(B, W, 64), "wy": torch.zeros(B, W, 4), "rel": torch.zeros(B, Q, W, 2), "mask": torch.zeros(B, W, dtype=torch.bool)}
    for b, t in enumerate(tasks):
        n = t["wf"].shape[0]; out["wf"][b, :n] = torch.tensor(t["wf"]); out["wy"][b, :n] = torch.tensor(t["wy"])
        out["rel"][b, :, :n] = torch.tensor(t["rel"]); out["mask"][b, :n] = True
    return out


# ------------------------------------------------------------------ model
def mlp(i, h, o):
    return nn.Sequential(nn.Linear(i, h), nn.GELU(), nn.Linear(h, h), nn.GELU(), nn.Linear(h, o))


class Head(nn.Module):
    def __init__(self, d=64):
        super().__init__()
        self.q, self.w = mlp(64, d, d), mlp(64 + 4, d, d)
        self.pair = mlp(2 * d + 4, 128, 1 + d)
        self.out = mlp(2 * d + 2, d, 1)

    def forward(self, b):
        eq, ew = self.q(b["qf"]), self.w(torch.cat([b["wf"], b["wy"]], -1))          # (B,Q,d), (B,W,d)
        Q, W = eq.shape[1], ew.shape[1]
        dist = b["rel"].norm(dim=-1, keepdim=True)
        x = torch.cat([eq[:, :, None].expand(-1, -1, W, -1), ew[:, None].expand(-1, Q, -1, -1), b["rel"], dist, torch.log(dist + 0.05)], -1)
        pr = self.pair(x); logit, val = pr[..., 0], pr[..., 1:]
        m = b["mask"][:, None, :]
        a = torch.softmax(logit.masked_fill(~m, -1e9), -1)
        pooled = (a[..., None] * val).sum(2)
        inv = (1 / (dist[..., 0] + 0.05) ** 2) * m
        idw = (inv * b["wy"][:, None, :, 1]).sum(-1) / inv.sum(-1)
        nn_d = dist[..., 0].masked_fill(~m, 1e9).min(-1).values
        return self.out(torch.cat([eq, pooled, idw[..., None], torch.log(nn_d[..., None] + 0.05)], -1))[..., 0]


# ------------------------------------------------------------------ train / calibrate / eval
def sources(arm, split):
    if arm in ("a", "a_pure", "a_planted"):
        kinds = {"a": ["pure", "planted"], "a_pure": ["pure"], "a_planted": ["planted"]}[arm]
        return [s for k in kinds for s in load_sim(k, split)], True
    other = arm.split("_")[1]                              # b_f3 = trained on F3 (evaluated on Parihaka)
    return [load_real(other, "train" if split == "train" else "val")], True


def train(a):
    torch.manual_seed(SEED); torch.set_num_threads(a.threads); rng = np.random.default_rng([SEED, hash(a.arm) % 1000])
    tr, crop = sources(a.arm, "train"); va, _ = sources(a.arm, "val")
    model = Head()
    if a.init:
        model.load_state_dict(torch.load(a.init)["model"])
    opt = torch.optim.Adam(model.parameters(), lr=LR); bce = nn.BCEWithLogitsLoss()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); log = open(out / "train_log.txt", "a"); t0 = time.time(); hist = []
    steps = a.steps or STEPS
    for step in range(1, steps + 1):
        b = collate([sample_task(rng, tr[rng.integers(len(tr))], crop) for _ in range(TASKS)])
        loss = bce(model(b), b["y"]); opt.zero_grad(); loss.backward(); opt.step(); hist.append(loss.item())
        if step % 200 == 0 or step == steps:
            msg = f"step {step}: BCE {np.mean(hist[-200:]):.4f} ({time.time() - t0:.0f} s)"; print(msg, flush=True); log.write(msg + "\n"); log.flush()
    # Platt calibration + validation on held-out tasks of the training source
    model.eval(); vr = np.random.default_rng([SEED, 777]); Z, Y, NW = [], [], []
    with torch.no_grad():
        for _ in range(200):
            t = sample_task(vr, va[vr.integers(len(va))], crop); z = model(collate([t]))[0].numpy(); Z.append(z); Y.append(t["y"]); NW.append(np.full(z.size, len(t["wf"])))
    Z, Y, NW = np.concatenate(Z), np.concatenate(Y), np.concatenate(NW)
    from sklearn.linear_model import LogisticRegression
    pl = LogisticRegression(C=1e6).fit(Z[:, None], Y); ca, cb = float(pl.coef_[0, 0]), float(pl.intercept_[0])
    p = 1 / (1 + np.exp(-(ca * Z + cb)))
    val = {"brier_cal": float(((p - Y) ** 2).mean()), "brier_const": float(((Y.mean() - Y) ** 2).mean()),
           "brier_by_wells": {f"{lo}-{hi}": float(((p - Y) ** 2)[(NW >= lo) & (NW <= hi)].mean()) for lo, hi in [(3, 7), (8, 19), (20, 60)]}}
    torch.save({"model": model.state_dict(), "platt": [ca, cb], "arm": a.arm, "val": val}, out / "head.pt")
    json.dump({"arm": a.arm, "steps": steps, "init": a.init, "platt": [ca, cb], "val": val, "runtime_s": round(time.time() - t0),
               "final_bce": float(np.mean(hist[-200:]))}, open(out / "meta.json", "w"), indent=1)
    print("VAL", json.dumps(val))


def evaluate(a):
    from parihaka_audit import load_array, to_il_xl_z
    from scoring import reservoir_lut
    from wells import fold_masks
    ck = torch.load(a.ckpt); model = Head(); model.load_state_dict(ck["model"]); model.eval(); ca, cb = ck["platt"]
    D = REAL[a.survey]; cfg = tomllib.loads(Path(D["config"]).read_text()); dec = cfg["decision"]
    lab = to_il_xl_z(load_array(D["labels"]), cfg["parihaka"]["axis_order"], []); lut = reservoir_lut(cfg, lab); n_il, n_xl, n_z = lab.shape; del lab
    z0, z1 = dec["eval_window_samples"]; z1 = n_z if z1 == -1 else min(z1, n_z)
    split = json.loads(Path(D["split"]).read_text()); sp = dec["candidate_spacing_traces"]
    lat = np.zeros((n_il, n_xl), bool); lat[sp // 2::sp, sp // 2::sp] = True
    feat = np.load(SIM / f"real_{a.survey}_feat64.npy"); exp = {}
    for tag in ["n5", "n15", "n40", "n300"]:
        for fold in range(4):
            W = np.load(f"{D['bench']}/wells_{tag}_f{fold}.npz"); wi, wx = W["il"].astype(int), W["xl"].astype(int)
            res = lut[W["facies"][:, z0:z1].astype(np.int64)].astype(bool); net = res.sum(1); zz = np.arange(res.shape[1])
            cen = np.where(net > 0, (res * zz).sum(1) / np.maximum(net, 1), -1)
            Sw = Survey(feat, None, np.zeros((n_il, n_xl), np.int16), np.full((n_il, n_xl), -1, np.float32), D["zlen"])
            Sw.n[wi, wx] = net; Sw.c[wi, wx] = cen
            test, _ = fold_masks(split, fold, (n_il, n_xl)); ci, cx = np.nonzero(lat & test)
            with torch.no_grad():
                z = model(collate([make_inputs(Sw, wi, wx, ci, cx, n_il * n_xl)]))[0].numpy()
            p = 1 / (1 + np.exp(-(ca * z + cb)))
            exp[f"{a.name}_{tag}_f{fold}"] = {"n": int(ci.size), "il0": int(ci[0]), "xl0": int(cx[0]), "p": [round(float(x), 5) for x in p]}
    json.dump(exp, open(a.out, "w")); print("wrote", len(exp), "runs to", a.out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["labels", "train", "eval"])
    ap.add_argument("--arm"); ap.add_argument("--init"); ap.add_argument("--steps", type=int, default=0); ap.add_argument("--out")
    ap.add_argument("--ckpt"); ap.add_argument("--survey"); ap.add_argument("--name", default="np19"); ap.add_argument("--threads", type=int, default=1)
    a = ap.parse_args()
    if a.cmd == "labels":
        for n in REAL: real_labels(n); print("labels", n)
    elif a.cmd == "train":
        train(a)
    else:
        evaluate(a)
