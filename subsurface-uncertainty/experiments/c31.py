"""#31 — C1 retrained from scratch with condition dropout (classifier-free guidance built in).

#29: guidance brings the generator's coverage into band, but its condition-dropout fine-tune of #26 cost accuracy.
Here the #26 training recipe is repeated exactly (same bank, 40,000 steps, batch 32, AdamW 2e-4 with 1,000-step
warm-up then cosine, EMA 0.999) with seed 31 and condition dropout from step 0 (probability 0.15 per sample:
P channel -> -1, feature channels -> 0; wells, well mask, survey mask always kept, as #29).

  train : python experiments/c31.py train --bank cbank26 --out run31
  tune  : #28's tune tasks (maps 2e7 + 1000 n + k, wells seed [28, 1], 25 per count), w in (1, 1.5, 2, 3);
          w* = argmin of the mean over 40 and 300 wells of CRPS_gen / CRPS_sim (ties within 1e-4 -> smaller w)
  gate  : 50 fresh tasks per count (maps 5e7 + 1000 n + k, wells seed [31, 2]) at w* (w = 1 reported); #28's criteria.
"""
import argparse, json, math, sys, time
from pathlib import Path
import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import c26  # noqa: E402
import c28  # noqa: E402
import c29  # noqa: E402

PDROP = 0.15


def train(a):
    torch.manual_seed(31); dev = a.device; model = c26.UNet().to(dev); ab = c26.schedule(dev); steps = a.steps or c26.STEPS
    opt = torch.optim.AdamW(model.parameters(), lr=c26.LR, weight_decay=0.0)
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / 1000) * 0.5 * (1 + math.cos(math.pi * min(s, steps) / steps)))
    ema = c26.UNet().to(dev); ema.load_state_dict(model.state_dict()); [q.requires_grad_(False) for q in ema.parameters()]
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); start = 0; t0 = time.time(); hist = []
    if (out / "c.pt").exists():
        ck = torch.load(out / "c.pt", map_location=dev); model.load_state_dict(ck["model"]); ema.load_state_dict(ck["ema"])
        opt.load_state_dict(ck["opt"]); sched.load_state_dict(ck["sched"]); start = ck["step"]; print("resumed at", start, flush=True)
        if start >= steps: return
    dl = torch.utils.data.DataLoader(c26.CTasks(a.bank), batch_size=None, num_workers=a.workers, persistent_workers=a.workers > 0)
    for step, (x0, c) in enumerate(dl, start + 1):
        x0, c = x0.to(dev), c.to(dev); sm = c[:, 3:4]
        dm = torch.rand(c.shape[0], device=dev) < PDROP; c = torch.where(dm[:, None, None, None], c29.drop(c), c)
        tt = torch.randint(0, c26.TSTEPS, (x0.shape[0],), device=dev); e = torch.randn_like(x0); abt = ab[tt][:, None, None, None]
        xt = abt.sqrt() * x0 + (1 - abt).sqrt() * e
        loss = (((model(xt, c, tt) - e) ** 2) * sm).sum() / sm.sum()
        opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step(); sched.step(); hist.append(loss.item())
        with torch.no_grad():
            for pe, pm in zip(ema.parameters(), model.parameters()):
                pe.mul_(0.999).add_(pm, alpha=0.001)
        if step % 250 == 0:
            print(f"step {step}: loss {np.mean(hist[-250:]):.4f} ({time.time() - t0:.0f} s)", flush=True)
        if step % 2500 == 0 or step == steps:
            torch.save({"model": model.state_dict(), "ema": ema.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(), "step": step}, out / "c.pt.tmp")
            (out / "c.pt.tmp").replace(out / "c.pt")
        if step >= steps:
            break


def tune(a):
    model, enc = c28.load(a); res = c29.run(a, model, enc, c29.WS, 2 * 10 ** 7, [28, 1], a.n_tune, "TUNE31(w)")
    score = {w: float(np.mean([res[n][str(w)]["crps_c"] / max(res[n][str(w)]["crps_k"], 1e-9) for n in (40, 300)])) for w in c29.WS}
    best = min(c29.WS, key=lambda w: (round(score[w], 4), w))
    print("TUNE31 score", {str(w): round(s, 4) for w, s in score.items()}, "w*", best, flush=True)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    json.dump({"results": res, "score": {str(w): s for w, s in score.items()}, "w": best}, open(out / "tune.json", "w"), indent=1)


def gate(a):
    out = Path(a.out); w = json.load(open(out / "tune.json"))["w"]; ws = (w,) if w == 1.0 else (w, 1.0)
    model, enc = c28.load(a); res = c29.run(a, model, enc, ws, 5 * 10 ** 7, [31, 2], a.n_gate, "GATE31(w)")
    r = {n: res[n][str(w)] for n in c28.COUNTS}
    ok = all(0.75 <= r[n]["cov_c"] <= 0.85 and r[n]["crps_c"] < r[n]["crps_k"] and r[n]["brier_c"] <= r[n]["brier_b"] + 0.005 for n in (40, 300)) \
        and max(r[n]["well_err"] for n in c28.COUNTS) < 0.05
    print("GATE31 w", w, "PASS" if ok else "FAIL", flush=True)
    json.dump({"results": res, "w": w, "pass": bool(ok)}, open(out / "gate.json", "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["train", "tune", "gate"])
    ap.add_argument("--bank"); ap.add_argument("--workers", type=int, default=4); ap.add_argument("--steps", type=int, default=0)
    ap.add_argument("--ckpt"); ap.add_argument("--enc"); ap.add_argument("--out", default="run31"); ap.add_argument("--device", default="cuda")
    ap.add_argument("--n-real", type=int, default=16); ap.add_argument("--n-tune", type=int, default=25); ap.add_argument("--n-gate", type=int, default=50)
    a = ap.parse_args(); torch.manual_seed(31); {"train": train, "tune": tune, "gate": gate}[a.cmd](a)
