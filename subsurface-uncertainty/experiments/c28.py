"""#28 — C1 spread calibration (no retraining).

The #26 generator's realizations are over-dispersed on synthetic tasks. Its sampler is deterministic DDIM, so the
spread comes only from the starting noise; scaling that noise by tau < 1 narrows the ensemble.

  tune : 25 prior-v6 tasks per count (maps 2e7 + 1000 n + k, wells seed [28, 1]), every tau in TAUS with the same
         starting noise; tau* = argmin over TAUS of the mean over 40 and 300 wells of CRPS_gen / CRPS_sim
         (ties within 1e-4 -> larger tau). Writes run28/tune.json.
  gate : 50 fresh tasks per count (maps 3e7 + 1000 n + k, wells seed [28, 2]), tau* and tau = 1 (reported).
         Pass at tau*: at 40 and 300 wells PIT coverage 0.75-0.85, CRPS_gen < CRPS_sim, Brier_gen <= Brier_enc + 0.005;
         max well error < 0.05 H at all counts. Writes run28/gate.json.

Coverage: randomised PIT of the true block volume among the R realizations, fraction with PIT in [0.1, 0.9]
(nominal 0.80 for a calibrated ensemble of any size). The #26 / scoring.py estimator (truth inside the ensemble's
10-90% percentiles) is also reported as cov_old; for 16 calibrated members it averages ~0.71, not 0.80.
"""
import argparse, json, sys, time
from pathlib import Path
import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import c26  # noqa: E402
import pfn23  # noqa: E402

TAUS = (1.0, 0.85, 0.7, 0.55, 0.4)
COUNTS = (5, 15, 40, 300)
N = c26.N


def pit_cov(vs, vt, rng):
    R = vs.shape[0]; below = (vs < vt).sum(0); eq = (vs == vt).sum(0)
    pit = (below + rng.random(len(vt)) * (eq + 1)) / (R + 1)
    return float(((pit >= 0.1) & (pit <= 0.9)).mean())


def old_cov(vs, vt):
    lo, hi = np.quantile(vs, .1, axis=0), np.quantile(vs, .9, axis=0); return float(((vt >= lo) & (vt <= hi)).mean())


def load(a):
    dev = a.device; ck = torch.load(a.ckpt, map_location="cpu"); model = c26.UNet(); model.load_state_dict(ck["ema"]); model.eval().to(dev)
    enc = pfn23.PFN23(); enc.load_state_dict(torch.load(a.enc, map_location="cpu")["model"]); enc.eval().to(dev)
    return model, enc


def run(a, model, enc, taus, map_base, well_seed, n_tasks, tag):
    dev = a.device; R = a.n_real; rng = np.random.default_rng(well_seed); prng = np.random.default_rng([28, 77, well_seed[1]])
    gi, gj = np.meshgrid(c26.CELL, c26.CELL, indexing="ij")
    q = torch.tensor(np.column_stack([gi.ravel(), gj.ravel()]), dtype=torch.float32, device=dev)[None]
    res = {}; t0 = time.time()
    for n in COUNTS:
        rows = {t: [] for t in taus}; base = []
        for k in range(n_tasks):
            T, Fm, ext, _ = c26.bank_map(map_base + 1000 * n + k); T = T.astype(np.float32); Fm = Fm.astype(np.float32)
            ni, nx = max(1, int(round(ext[0] * N))), max(1, int(round(ext[1] * N))); cells = np.array([(i, j) for i in range(ni) for j in range(nx)])
            wc = cells[rng.choice(len(cells), min(n, len(cells)), replace=False)]; wm = np.zeros((N, N), np.uint8); wm[wc[:, 0], wc[:, 1]] = 1
            wxy = torch.tensor(c26.CELL[wc], dtype=torch.float32, device=dev)[None]
            P = c26.encoder_pmap(enc, wxy, torch.tensor(T[wc[:, 0], wc[:, 1]], device=dev)[None], torch.tensor(Fm[:, wc[:, 0], wc[:, 1]].T, device=dev)[None],
                                 q, torch.tensor(Fm.reshape(c26.K, -1).T, device=dev)[None], dev)[0].reshape(N, N).cpu().numpy()
            Rk = c26.kriging_reals(rng, wc, T[wc[:, 0], wc[:, 1]], ext, R)
            m = np.zeros((N, N), bool); m[:ni, :nx] = True; y = (T >= 1)[m]
            vt = c26.block_volumes(T, ext); vk = c26.block_volumes(Rk, ext)
            base.append({"crps_k": np.mean([c26.crps(vk[:, b], vt[b]) for b in range(len(vt))]), "cov_k": pit_cov(vk, vt, prng), "cov_old_k": old_cov(vk, vt),
                         "brier_b": float(((P[m] - y) ** 2).mean()), "brier_k": float((((Rk >= 1).mean(0)[m] - y) ** 2).mean())})
            cond = c26.cond_tensor(P, wm, T, Fm, ext)
            for t in taus:   # same starting noise for every tau (common random numbers)
                g = torch.Generator(device=dev).manual_seed(28_000_000 + map_base // 10 ** 6 * 100_000 + 1000 * n + k)
                Rc = c26.sample(model, cond, R, dev, gen=g, tau=t); vc = c26.block_volumes(Rc, ext)
                rows[t].append({"crps_c": np.mean([c26.crps(vc[:, b], vt[b]) for b in range(len(vt))]), "cov_c": pit_cov(vc, vt, prng),
                                "cov_old_c": old_cov(vc, vt), "brier_c": float((((Rc >= 1).mean(0)[m] - y) ** 2).mean()),
                                "well_err": float(np.abs(Rc[:, wm > 0] - np.minimum(T[wm > 0], c26.from_x(1.0))).max())})
        b = {k: float(np.mean([r[k] for r in base])) for k in base[0]}
        res[n] = {str(t): {**{k: float(np.mean([r[k] for r in rows[t]])) for k in rows[t][0]}, **b} for t in taus}
        for t in taus:
            r = res[n][str(t)]
            print(f"{tag} {n} wells tau {t}: crps_c {r['crps_c']:.3f} crps_k {r['crps_k']:.3f} cov_c {r['cov_c']:.3f} cov_k {r['cov_k']:.3f} "
                  f"covold_c {r['cov_old_c']:.3f} covold_k {r['cov_old_k']:.3f} brier_c {r['brier_c']:.4f} brier_b {r['brier_b']:.4f} "
                  f"brier_k {r['brier_k']:.4f} well_err {r['well_err']:.2e} ({time.time() - t0:.0f} s)", flush=True)
    return res


def tune(a):
    model, enc = load(a); res = run(a, model, enc, TAUS, 2 * 10 ** 7, [28, 1], a.n_tune, "TUNE")
    score = {t: float(np.mean([res[n][str(t)]["crps_c"] / max(res[n][str(t)]["crps_k"], 1e-9) for n in (40, 300)])) for t in TAUS}
    best = min(TAUS, key=lambda t: (round(score[t], 4), -t))
    print("TUNE score", {str(t): round(s, 4) for t, s in score.items()}, "tau*", best, flush=True)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    json.dump({"results": res, "score": {str(t): s for t, s in score.items()}, "tau": best}, open(out / "tune.json", "w"), indent=1)


def gate(a):
    out = Path(a.out); tau = json.load(open(out / "tune.json"))["tau"]; taus = (tau,) if tau == 1.0 else (tau, 1.0)
    model, enc = load(a); res = run(a, model, enc, taus, 3 * 10 ** 7, [28, 2], a.n_gate, "GATE")
    r = {n: res[n][str(tau)] for n in COUNTS}
    ok = all(0.75 <= r[n]["cov_c"] <= 0.85 and r[n]["crps_c"] < r[n]["crps_k"] and r[n]["brier_c"] <= r[n]["brier_b"] + 0.005 for n in (40, 300)) \
        and max(r[n]["well_err"] for n in COUNTS) < 0.05
    print("GATE28 tau", tau, "PASS" if ok else "FAIL", flush=True)
    json.dump({"results": res, "tau": tau, "pass": bool(ok)}, open(out / "gate.json", "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["tune", "gate"]); ap.add_argument("--ckpt", required=True)
    ap.add_argument("--enc", required=True); ap.add_argument("--out", default="run28"); ap.add_argument("--device", default="cuda")
    ap.add_argument("--n-real", type=int, default=16); ap.add_argument("--n-tune", type=int, default=25); ap.add_argument("--n-gate", type=int, default=50)
    a = ap.parse_args(); torch.manual_seed(28); {"tune": tune, "gate": gate}[a.cmd](a)
