#!/usr/bin/env python3
"""REGISTRY #18: label-free seismic encoder (2D masked-reconstruction U-Net) -> attribute maps for baseline_ik.py.

Trained on raw seismic sections of every survey given (inline and crossline, every trace), no labels of any kind.
Features: the last decoder layer's channels, averaged in 4 equal depth bins of each survey's evaluation window,
inline and crossline averaged; PCA per survey over all traces -> ssl_pc1..K maps (il, xl), float32.

  python ssl_encoder.py train --survey parihaka=PATH:WINDOW_Z0:WINDOW_Z1 --survey f3=PATH:0:255 --out runs/ssl18
  python ssl_encoder.py embed --model runs/ssl18/encoder.pt --survey NAME=PATH:Z0:Z1 --out DIR_FOR_ATTRIBUTE_MAPS
"""
import argparse, hashlib, json, time
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

# ---- frozen settings (REGISTRY #18) ----
PATCH_Z, PATCH_X = 256, 64
MASK_RATIO, MASK_RUN = 0.5, 4
GAIN = (0.5, 2.0)
BASE = 16
LR, BATCH, STEPS, SEED = 1e-3, 16, 3000, 0
N_BINS, N_PC = 4, 8


def conv_block(cin, cout):
    return nn.Sequential(nn.Conv2d(cin, cout, 3, padding=1), nn.GroupNorm(4, cout), nn.GELU(),
                         nn.Conv2d(cout, cout, 3, padding=1), nn.GroupNorm(4, cout), nn.GELU())


class UNet2D(nn.Module):
    """3 down-sampling levels (16-32-64, bottleneck 128); input = masked amplitude + mask; output = amplitude."""
    def __init__(self, base=BASE):
        super().__init__()
        c = [base, base * 2, base * 4, base * 8]
        self.e0, self.e1, self.e2, self.b = conv_block(2, c[0]), conv_block(c[0], c[1]), conv_block(c[1], c[2]), conv_block(c[2], c[3])
        self.u2, self.d2 = nn.ConvTranspose2d(c[3], c[2], 2, 2), conv_block(c[2] * 2, c[2])
        self.u1, self.d1 = nn.ConvTranspose2d(c[2], c[1], 2, 2), conv_block(c[1] * 2, c[1])
        self.u0, self.d0 = nn.ConvTranspose2d(c[1], c[0], 2, 2), conv_block(c[0] * 2, c[0])
        self.head = nn.Conv2d(c[0], 1, 1)

    def forward(self, x, return_features=False):
        e0 = self.e0(x); e1 = self.e1(F.max_pool2d(e0, 2)); e2 = self.e2(F.max_pool2d(e1, 2)); b = self.b(F.max_pool2d(e2, 2))
        d2 = self.d2(torch.cat([self.u2(b), e2], 1)); d1 = self.d1(torch.cat([self.u1(d2), e1], 1)); d0 = self.d0(torch.cat([self.u0(d1), e0], 1))
        return d0 if return_features else self.head(d0)


def parse_survey(s):
    name, rest = s.split("=", 1); path, z0, z1 = rest.rsplit(":", 2)
    return name, path, int(z0), int(z1)


def load(path):
    """(il, xl, z) array; memory-mapped where possible."""
    a = np.load(path, mmap_mode="r")
    assert a.ndim == 3, a.shape
    return a


def normalise(x):
    """divide by the 95th percentile of |amplitude| (per patch / section)."""
    s = np.percentile(np.abs(x), 95)
    return x / (s if s > 0 else 1.0)


def column_mask(rng, width):
    """True = masked trace column; runs of MASK_RUN columns until ~MASK_RATIO of the width is masked."""
    m = np.zeros(width, bool)
    while m.mean() < MASK_RATIO:
        s = rng.integers(0, width); m[s:s + MASK_RUN] = True
    return m


def sample_patch(rng, vols):
    name, v, _, _ = vols[rng.integers(len(vols))]
    n_il, n_xl, n_z = v.shape
    if rng.random() < 0.5:   # inline section: fixed il, x = xl
        i = rng.integers(n_il); x0 = rng.integers(0, n_xl - PATCH_X + 1); sec = np.asarray(v[i, x0:x0 + PATCH_X, :], np.float32).T
    else:                    # crossline section: fixed xl, x = il
        j = rng.integers(n_xl); x0 = rng.integers(0, n_il - PATCH_X + 1); sec = np.asarray(v[x0:x0 + PATCH_X, j, :], np.float32).T
    if sec.shape[0] >= PATCH_Z:
        z0 = rng.integers(0, sec.shape[0] - PATCH_Z + 1); sec = sec[z0:z0 + PATCH_Z]
    else:
        sec = np.pad(sec, ((0, PATCH_Z - sec.shape[0]), (0, 0)))
    sec = normalise(sec) * rng.uniform(*GAIN) * (1 if rng.random() < 0.5 else -1)
    return sec


def train(a):
    torch.manual_seed(SEED); rng = np.random.default_rng(SEED); torch.set_num_threads(a.threads)
    vols = [(n, load(p), z0, z1) for n, p, z0, z1 in map(parse_survey, a.survey)]
    model = UNet2D(); opt = torch.optim.Adam(model.parameters(), lr=LR)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); log = open(out / "train_log.txt", "a")
    steps = a.steps or STEPS; t0 = time.time(); hist = []
    for step in range(1, steps + 1):
        x = np.stack([sample_patch(rng, vols) for _ in range(BATCH)])                    # (B, Z, X)
        m = np.stack([column_mask(rng, PATCH_X) for _ in range(BATCH)])                   # (B, X)
        mz = np.broadcast_to(m[:, None, :], x.shape)
        inp = torch.from_numpy(np.stack([np.where(mz, 0, x), mz.astype(np.float32)], 1).astype(np.float32))
        tgt = torch.from_numpy(x[:, None].astype(np.float32)); msk = torch.from_numpy(mz[:, None].astype(np.float32))
        pred = model(inp); loss = ((pred - tgt) ** 2 * msk).sum() / msk.sum()
        opt.zero_grad(); loss.backward(); opt.step(); hist.append(loss.item())
        if step % 50 == 0 or step == steps:
            msg = f"step {step}: masked MSE {np.mean(hist[-50:]):.4f} ({time.time() - t0:.0f} s)"; print(msg, flush=True); log.write(msg + "\n"); log.flush()
    torch.save(model.state_dict(), out / "encoder.pt")
    src = Path(__file__).read_bytes()
    json.dump({"steps": steps, "final_masked_mse_last50": float(np.mean(hist[-50:])), "first_masked_mse_first50": float(np.mean(hist[:50])),
               "surveys": a.survey, "script_sha256": hashlib.sha256(src).hexdigest()[:16], "runtime_s": round(time.time() - t0)},
              open(out / "train_meta.json", "w"), indent=1)


@torch.no_grad()
def section_features(model, sec, z0, z1):
    """sec (Z, X) raw -> (X, BASE * N_BINS) features: last decoder layer averaged in N_BINS depth bins of [z0, z1)."""
    Z, X = sec.shape; pz, px = (-Z) % 8, (-X) % 8
    s = np.pad(normalise(sec.astype(np.float32)), ((0, pz), (0, px)), mode="reflect")
    inp = torch.from_numpy(np.stack([s, np.zeros_like(s)])[None])
    f = model(inp, return_features=True)[0, :, :Z, :X].numpy()                              # (C, Z, X)
    edges = np.linspace(z0, z1, N_BINS + 1).round().astype(int)
    return np.concatenate([f[:, edges[k]:edges[k + 1]].mean(1) for k in range(N_BINS)], 0).T   # (X, C * N_BINS)


def embed(a):
    torch.set_num_threads(a.threads)
    model = UNet2D(); model.load_state_dict(torch.load(a.model)); model.eval()
    name, path, z0, z1 = parse_survey(a.survey[0]); v = load(path); n_il, n_xl, n_z = v.shape; z1 = min(z1, n_z)
    t0 = time.time(); fi = np.zeros((n_il, n_xl, BASE * N_BINS), np.float32); fx = np.zeros_like(fi)
    for i in range(n_il):
        fi[i] = section_features(model, np.asarray(v[i], np.float32).T, z0, z1)
        if i % 100 == 0: print(f"{name} inline {i}/{n_il} ({time.time() - t0:.0f} s)", flush=True)
    for j in range(n_xl):
        fx[:, j] = section_features(model, np.asarray(v[:, j], np.float32).T, z0, z1)
        if j % 100 == 0: print(f"{name} crossline {j}/{n_xl} ({time.time() - t0:.0f} s)", flush=True)
    feat = ((fi + fx) / 2).reshape(-1, BASE * N_BINS); del fi, fx
    mu, sd = feat.mean(0), feat.std(0) + 1e-8; z = (feat - mu) / sd
    u, s, vt = np.linalg.svd(z[np.random.default_rng(0).choice(len(z), min(len(z), 200000), replace=False)], full_matrices=False)
    pcs = (z @ vt[:N_PC].T).reshape(n_il, n_xl, N_PC); var = (s ** 2 / (s ** 2).sum())[:N_PC]
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    for k in range(N_PC):
        np.save(out / f"ssl_pc{k + 1}.npy", pcs[..., k].astype(np.float32))
    (out / "README.txt").write_text(f"REGISTRY #18 label-free encoder maps for {name}: ssl_pc1..{N_PC} = PCA of {BASE * N_BINS} encoder "
                                    f"features per trace (window [{z0}, {z1}), {N_BINS} depth bins, inline+crossline averaged).\n"
                                    f"explained variance: {', '.join(f'{x:.3f}' for x in var)}\nmodel: {a.model}\n")
    print(f"{name}: wrote {N_PC} maps to {out} in {time.time() - t0:.0f} s; explained variance {var.round(3).tolist()}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["train", "embed"])
    ap.add_argument("--survey", action="append", required=True, help="NAME=PATH:Z0:Z1 (Z0:Z1 = evaluation window on the file's z axis)")
    ap.add_argument("--model"); ap.add_argument("--out", required=True)
    ap.add_argument("--steps", type=int, default=0, help="smoke tests only; 0 = registered STEPS")
    ap.add_argument("--threads", type=int, default=2)
    a = ap.parse_args(); train(a) if a.cmd == "train" else embed(a)
