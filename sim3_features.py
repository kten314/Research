#!/usr/bin/env python3
"""REGISTRY #19 features: frozen #18 encoder, last decoder layer (16 ch) averaged in 16 depth bins (256 values per
trace), inline + crossline averaged, then PCA to 64 fitted on the two real surveys (unsupervised).

  python sim3_features.py real --out /tmp/sim3     # real-survey features + the PCA
"""
import argparse, sys
from pathlib import Path
import numpy as np
import torch
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ssl_encoder import UNet2D, normalise  # noqa: E402

ENC = str(Path(__file__).resolve().parent / "runs/ssl18/encoder.pt")
N_BINS, N_PC = 16, 64
PCA_PATH = "/tmp/sim3/pca64.npz"


class Featurizer:
    def __init__(self, threads=1, pca=PCA_PATH):
        torch.set_num_threads(threads)
        self.m = UNet2D(); self.m.load_state_dict(torch.load(ENC)); self.m.eval()
        self.pca = np.load(pca) if pca and Path(pca).exists() else None

    @torch.no_grad()
    def _section(self, sec, z0, z1):
        """sec (Z, X) -> (X, 16 * N_BINS)."""
        Zs, X = sec.shape; pz, px = (-Zs) % 8, (-X) % 8
        s = np.pad(normalise(sec.astype(np.float32)), ((0, pz), (0, px)), mode="reflect")
        f = self.m(torch.from_numpy(np.stack([s, np.zeros_like(s)])[None]), return_features=True)[0, :, :Zs, :X].numpy()
        e = np.linspace(z0, z1, N_BINS + 1).round().astype(int)
        return np.concatenate([f[:, e[k]:e[k + 1]].mean(1) for k in range(N_BINS)], 0).T

    @torch.no_grad()
    def _sections(self, secs, z0, z1):
        """list of same-shape sections (Z, X) -> (n, X, 16 * N_BINS), one batched forward pass."""
        Zs, X = secs[0].shape; pz, px = (-Zs) % 8, (-X) % 8
        s = np.stack([np.pad(normalise(q.astype(np.float32)), ((0, pz), (0, px)), mode="reflect") for q in secs])
        x = torch.from_numpy(np.stack([s, np.zeros_like(s)], 1))
        f = self.m(x, return_features=True)[:, :, :Zs, :X].numpy()                      # (n, C, Z, X)
        e = np.linspace(z0, z1, N_BINS + 1).round().astype(int)
        return np.concatenate([f[:, :, e[k]:e[k + 1]].mean(2) for k in range(N_BINS)], 1).transpose(0, 2, 1)

    def raw(self, vol, z0=0, z1=None, bs=32):
        """vol (il, xl, z) -> (il, xl, 256) float32 (sections batched)."""
        z1 = vol.shape[2] if z1 is None else z1; n_il, n_xl = vol.shape[:2]
        fi = np.zeros((n_il, n_xl, 16 * N_BINS), np.float32); fx = np.zeros_like(fi)
        for i in range(0, n_il, bs):
            fi[i:i + bs] = self._sections([np.asarray(vol[k], np.float32).T for k in range(i, min(i + bs, n_il))], z0, z1)
        for j in range(0, n_xl, bs):
            fx[:, j:j + bs] = self._sections([np.asarray(vol[:, k], np.float32).T for k in range(j, min(j + bs, n_xl))], z0, z1).transpose(1, 0, 2)
        return (fi + fx) / 2

    def raw_tiled(self, vol, z0=0, z1=None, tile=128, step=64):
        """Like raw(), but every section is processed in windows of `tile` traces (the simulated surveys' width);
        each trace takes its features from the window where it is most central."""
        z1 = vol.shape[2] if z1 is None else z1; n_il, n_xl = vol.shape[:2]
        def tiled(sec):                                   # sec (Z, X) -> (X, F)
            X = sec.shape[1]; starts = list(range(0, max(X - tile, 0) + 1, step))
            if starts[-1] + tile < X: starts.append(X - tile)
            out = np.zeros((X, 16 * N_BINS), np.float32); best = np.full(X, 1e9)
            F = self._sections([sec[:, s0:s0 + tile] for s0 in starts], z0, z1) if X >= tile else [self._section(sec, z0, z1)]
            for s0, f in zip(starts, F):
                idx = np.arange(s0, min(s0 + tile, X))
                d = np.abs(idx - (s0 + tile / 2)); take = d < best[idx]; out[idx[take]] = f[: idx.size][take]; best[idx[take]] = d[take]
            return out
        fi = np.zeros((n_il, n_xl, 16 * N_BINS), np.float32); fx = np.zeros_like(fi)
        for i in range(n_il):
            fi[i] = tiled(np.asarray(vol[i], np.float32).T)
        for j in range(n_xl):
            fx[:, j] = tiled(np.asarray(vol[:, j], np.float32).T)
        return (fi + fx) / 2

    def project(self, raw):
        p = self.pca; return ((raw - p["mu"]) / p["sd"]) @ p["vt"][:N_PC].T

    def features(self, vol, z0=0, z1=None):
        return self.project(self.raw(vol, z0, z1)).astype(np.float32)


def real(out):
    from sim3 import SURVEYS, survey
    fz = Featurizer(threads=2, pca=None); raws = {}
    for name in SURVEYS:
        v, z0, z1 = survey(name); raws[name] = fz.raw(v, z0, z1); print(name, raws[name].shape, flush=True)
    rng = np.random.default_rng(0)
    sample = np.concatenate([r.reshape(-1, r.shape[-1])[rng.choice(r.shape[0] * r.shape[1], 100000, replace=False)] for r in raws.values()])
    mu, sd = sample.mean(0), sample.std(0) + 1e-6
    _, s, vt = np.linalg.svd((sample - mu) / sd, full_matrices=False)
    np.savez(Path(out) / "pca64.npz", mu=mu, sd=sd, vt=vt[:N_PC], explained=(s ** 2 / (s ** 2).sum())[:N_PC])
    fz.pca = np.load(Path(out) / "pca64.npz")
    for name, r in raws.items():
        np.save(Path(out) / f"real_{name}_feat64.npy", fz.project(r).astype(np.float16))
    print("PCA explained (first 64):", round(float((s ** 2 / (s ** 2).sum())[:N_PC].sum()), 3))


def real_tiled(out):
    """REGISTRY #19 change (label-free check): real features in 128-trace tiles, projected with the same PCA."""
    from sim3 import SURVEYS, survey
    fz = Featurizer(threads=1)
    for name in SURVEYS:
        v, z0, z1 = survey(name); np.save(Path(out) / f"real_{name}_feat64.npy", fz.project(fz.raw_tiled(v, z0, z1)).astype(np.float16)); print(name, "tiled", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["real", "real_tiled"]); ap.add_argument("--out", required=True)
    a = ap.parse_args(); Path(a.out).mkdir(parents=True, exist_ok=True); real(a.out) if a.cmd == "real" else real_tiled(a.out)
