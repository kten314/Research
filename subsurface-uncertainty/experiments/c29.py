"""#29 — C1 with classifier-free guidance (fine-tune from #26, then tune the guidance weight).

#26/#28: the generator beats Gaussian simulation on block-volume CRPS but its ensembles are slightly too wide at
40 wells (PIT coverage 0.86-0.89). Hypothesis: it under-uses the soft conditioning (encoder P, seismic features).
Classifier-free guidance strengthens exactly that: eps = eps_u + w (eps_c - eps_u), w = 1 is the plain model.

  finetune : from run26/c.pt (model and EMA), 10,000 steps, batch 32, AdamW 5e-5 (500-step warm-up, then constant),
             EMA 0.999, seed 29; with probability 0.15 per sample the soft conditioning is dropped
             (P channel -> -1, feature channels -> 0); wells, well mask and survey mask are always kept.
  tune     : #28's tune tasks (maps 2e7 + 1000 n + k, wells seed [28, 1], 25 per count), w in WS;
             w* = argmin of the mean over 40 and 300 wells of CRPS_gen / CRPS_sim (ties within 1e-4 -> smaller w).
  gate     : 50 fresh tasks per count (maps 4e7 + 1000 n + k, wells seed [29, 2]) at w* (and w = 1, reported);
             #28's criteria (PIT coverage 0.75-0.85, CRPS_gen < CRPS_sim, Brier_gen <= Brier_enc + 0.005 at 40 and
             300 wells; max well error < 0.05 H at all counts).
"""
import argparse, json, math, sys, time
from pathlib import Path
import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import c26  # noqa: E402
import c28  # noqa: E402

WS = (1.0, 1.5, 2.0, 3.0)
PDROP, FT_STEPS, FT_LR = 0.15, 10000, 5e-5
N = c26.N


def drop(c):
    c = c.clone(); c[:, 0] = -1.0; c[:, 4:] = 0.0; return c


def finetune(a):
    torch.manual_seed(29); dev = a.device; ab = c26.schedule(dev)
    model = c26.UNet().to(dev); ema = c26.UNet().to(dev); ck = torch.load(a.init, map_location=dev)
    model.load_state_dict(ck["ema"]); ema.load_state_dict(ck["ema"]); [q.requires_grad_(False) for q in ema.parameters()]
    opt = torch.optim.AdamW(model.parameters(), lr=FT_LR, weight_decay=0.0)
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / 500))
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); start = 0; t0 = time.time(); hist = []
    if (out / "c.pt").exists():
        ck = torch.load(out / "c.pt", map_location=dev); model.load_state_dict(ck["model"]); ema.load_state_dict(ck["ema"])
        opt.load_state_dict(ck["opt"]); sched.load_state_dict(ck["sched"]); start = ck["step"]; print("resumed at", start, flush=True)
        if start >= a.ft_steps: return
    dl = torch.utils.data.DataLoader(c26.CTasks(a.bank), batch_size=None, num_workers=a.workers, persistent_workers=a.workers > 0)
    for step, (x0, c) in enumerate(dl, start + 1):
        x0, c = x0.to(dev), c.to(dev); sm = c[:, 3:4]
        dm = torch.rand(c.shape[0], device=dev) < PDROP; c = torch.where(dm[:, None, None, None], drop(c), c)
        tt = torch.randint(0, c26.TSTEPS, (x0.shape[0],), device=dev); e = torch.randn_like(x0); abt = ab[tt][:, None, None, None]
        xt = abt.sqrt() * x0 + (1 - abt).sqrt() * e
        loss = (((model(xt, c, tt) - e) ** 2) * sm).sum() / sm.sum()
        opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step(); sched.step(); hist.append(loss.item())
        with torch.no_grad():
            for pe, pm in zip(ema.parameters(), model.parameters()):
                pe.mul_(0.999).add_(pm, alpha=0.001)
        if step % 250 == 0:
            print(f"ft step {step}: loss {np.mean(hist[-250:]):.4f} ({time.time() - t0:.0f} s)", flush=True)
        if step % 2500 == 0 or step == a.ft_steps:
            torch.save({"model": model.state_dict(), "ema": ema.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(), "step": step}, out / "c.pt.tmp")
            (out / "c.pt.tmp").replace(out / "c.pt")
        if step >= a.ft_steps:
            break


@torch.no_grad()
def sample_cfg(model, cond, n_real, dev, steps=50, gen=None, w=1.0):
    """c26.sample with classifier-free guidance on the soft conditioning; w = 1 -> conditional model only."""
    ab = c26.schedule(dev); c = torch.tensor(cond, device=dev)[None].repeat(n_real, 1, 1, 1); cu = drop(c)
    wm, wv = c[:, 2:3], c[:, 1:2]; ts = torch.linspace(c26.TSTEPS - 1, 0, steps, device=dev).long()
    x = torch.randn((n_real, 1, N, N), device=dev, generator=gen)
    for i, t in enumerate(ts):
        abt = ab[t]
        if w == 1.0:
            eps = model(x, c, t.repeat(n_real))
        else:
            e2 = model(torch.cat([x, x]), torch.cat([c, cu]), t.repeat(2 * n_real)); eps = e2[n_real:] + w * (e2[:n_real] - e2[n_real:])
        x0 = ((x - (1 - abt).sqrt() * eps) / abt.sqrt()).clamp(-1, 1); x0 = torch.where(wm > 0, wv, x0)
        if i + 1 < len(ts):
            abn = ab[ts[i + 1]]; x = abn.sqrt() * x0 + (1 - abn).sqrt() * eps
        else:
            x = x0
    return c26.from_x(x[:, 0].cpu().numpy())


def run(a, model, enc, ws, map_base, well_seed, n_tasks, tag):
    """c28.run with the guided sampler; the 'tau' slot of c28.run carries w."""
    orig = c28.c26.sample
    c28.c26.sample = lambda m, cond, R, dev, gen=None, tau=1.0: sample_cfg(m, cond, R, dev, gen=gen, w=tau)
    try:
        return c28.run(a, model, enc, ws, map_base, well_seed, n_tasks, tag)
    finally:
        c28.c26.sample = orig


def tune(a):
    model, enc = c28.load(a); res = run(a, model, enc, WS, 2 * 10 ** 7, [28, 1], a.n_tune, "TUNE29(w)")
    score = {w: float(np.mean([res[n][str(w)]["crps_c"] / max(res[n][str(w)]["crps_k"], 1e-9) for n in (40, 300)])) for w in WS}
    best = min(WS, key=lambda w: (round(score[w], 4), w))
    print("TUNE29 score", {str(w): round(s, 4) for w, s in score.items()}, "w*", best, flush=True)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    json.dump({"results": res, "score": {str(w): s for w, s in score.items()}, "w": best}, open(out / "tune.json", "w"), indent=1)


def gate(a):
    out = Path(a.out); w = json.load(open(out / "tune.json"))["w"]; ws = (w,) if w == 1.0 else (w, 1.0)
    model, enc = c28.load(a); res = run(a, model, enc, ws, 4 * 10 ** 7, [29, 2], a.n_gate, "GATE29(w)")
    r = {n: res[n][str(w)] for n in c28.COUNTS}
    ok = all(0.75 <= r[n]["cov_c"] <= 0.85 and r[n]["crps_c"] < r[n]["crps_k"] and r[n]["brier_c"] <= r[n]["brier_b"] + 0.005 for n in (40, 300)) \
        and max(r[n]["well_err"] for n in c28.COUNTS) < 0.05
    print("GATE29 w", w, "PASS" if ok else "FAIL", flush=True)
    json.dump({"results": res, "w": w, "pass": bool(ok)}, open(out / "gate.json", "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["finetune", "tune", "gate"])
    ap.add_argument("--init"); ap.add_argument("--bank"); ap.add_argument("--workers", type=int, default=4); ap.add_argument("--ft-steps", type=int, default=FT_STEPS)
    ap.add_argument("--ckpt"); ap.add_argument("--enc"); ap.add_argument("--out", default="run29"); ap.add_argument("--device", default="cuda")
    ap.add_argument("--n-real", type=int, default=16); ap.add_argument("--n-tune", type=int, default=25); ap.add_argument("--n-gate", type=int, default=50)
    a = ap.parse_args(); torch.manual_seed(29); {"finetune": finetune, "tune": tune, "gate": gate}[a.cmd](a)
