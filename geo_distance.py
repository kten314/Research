"""Geology-path distance for kriging (REGISTRY #11).

Distance between two traces = cost of the cheapest 8-connected path between them on a cost map
(cost 1 everywhere, 1 + beta where the lineament statistic is above its 90th percentile), so wells on the far
side of a fault or strong discontinuity count as further away.

Path distances are not guaranteed to give a valid (positive-definite) kriging covariance. Landmark MDS
(de Silva & Tenenbaum 2004; the approach of Boisvert & Deutsch 2011 for locally varying anisotropy) gives every
trace coordinates in R^k whose straight-line distances approximate the path distances; kriging with those
coordinates is valid by construction. The embedding is computed on a coarse grid and interpolated.
"""
from __future__ import annotations

import numpy as np
from scipy import ndimage, sparse
from scipy.sparse.csgraph import dijkstra


def cost_map(lineament, beta, pct=90.0):
    hi = lineament > np.percentile(lineament, pct)
    return 1.0 + beta * hi.astype(np.float64)


def _grid_graph(c):
    """8-connected graph on a 2D cost grid; edge weight = step length x mean cost of its two nodes."""
    n0, n1 = c.shape
    idx = np.arange(n0 * n1).reshape(n0, n1)
    rows, cols, w = [], [], []
    for d0, d1 in [(0, 1), (1, 0), (1, 1), (1, -1)]:
        a0, b0 = slice(0, n0 - d0), slice(d0, n0)
        a1, b1 = (slice(0, n1 - d1), slice(d1, n1)) if d1 >= 0 else (slice(-d1, n1), slice(0, n1 + d1))
        a, b = idx[a0, a1].ravel(), idx[b0, b1].ravel()
        rows.append(a); cols.append(b); w.append(np.hypot(d0, d1) * 0.5 * (c.ravel()[a] + c.ravel()[b]))
    r, q, ww = np.concatenate(rows), np.concatenate(cols), np.concatenate(w)
    M = sparse.coo_matrix((ww, (r, q)), shape=(n0 * n1, n0 * n1)).tocsr()
    return M + M.T


def embed(lineament, beta, pct=90.0, step=None, n_landmarks=300, k_max=16, seed=0):
    """Coordinates (n_il, n_xl, k) in trace units whose Euclidean distances approximate path distances."""
    n_il, n_xl = lineament.shape
    step = step or max(1, int(round(max(n_il, n_xl) / 200)))
    # coarse cost: mean cost over each coarse cell (keeps the cost of crossing a thin feature about right)
    hi = (lineament > np.percentile(lineament, pct)).astype(np.float64)
    hc = ndimage.uniform_filter(hi, size=step, mode="nearest")[step // 2::step, step // 2::step]
    c = 1.0 + beta * hc
    G = _grid_graph(c)
    N = c.size
    rng = np.random.default_rng(seed)
    m = min(n_landmarks, N)
    # landmarks: farthest-point sampling (spread out), started from a random node
    L = [int(rng.integers(N))]
    dmin = dijkstra(G, indices=L[0])
    for _ in range(m - 1):
        L.append(int(np.argmax(dmin)))
        dmin = np.minimum(dmin, dijkstra(G, indices=L[-1]))
    D = dijkstra(G, indices=L) * step                          # (m, N) path distance in traces
    D2 = D ** 2
    DL = D2[:, L]                                              # landmark-landmark squared distances
    J = np.eye(m) - 1.0 / m
    B = -0.5 * J @ DL @ J
    ev, V = np.linalg.eigh(B)
    order = np.argsort(ev)[::-1]
    ev, V = ev[order], V[:, order]
    k = int(min(k_max, (ev > 1e-6 * ev[0]).sum()))
    Lpinv = V[:, :k] / np.sqrt(ev[:k])                         # (m, k)
    X = -0.5 * (D2 - DL.mean(1, keepdims=True)).T @ Lpinv      # (N, k) landmark MDS triangulation
    X = X.reshape(c.shape + (k,))
    # back to full resolution (coarse cell centres -> traces)
    full = np.stack([ndimage.zoom(X[..., j], (n_il / c.shape[0], n_xl / c.shape[1]), order=1)[:n_il, :n_xl]
                     for j in range(k)], -1)
    return full.astype(np.float64), {"step": step, "k": k, "landmarks": m,
                                     "eig_frac": float(ev[:k].sum() / ev[ev > 0].sum())}


def stress(lineament, beta, E, n_pairs=2000, seed=1, pct=90.0):
    """Check: relative error of embedded distances against exact path distances on random trace pairs."""
    n_il, n_xl = lineament.shape
    c = cost_map(lineament, beta, pct)
    G = _grid_graph(c)
    rng = np.random.default_rng(seed)
    src = rng.integers(n_il * n_xl, size=20)
    D = dijkstra(G, indices=src)
    dst = rng.integers(n_il * n_xl, size=(20, n_pairs // 20))
    true = np.take_along_axis(D, dst, 1).ravel()
    Ef = E.reshape(-1, E.shape[-1])
    emb = np.linalg.norm(Ef[np.repeat(src, n_pairs // 20)] - Ef[dst.ravel()], axis=1)
    ok = true > 20
    return float(np.median(np.abs(emb[ok] - true[ok]) / true[ok]))
