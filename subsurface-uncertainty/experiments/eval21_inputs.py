#!/usr/bin/env python3
"""REGISTRY #21: B2 inputs = the #20 inputs (eval20_SURVEY.json) + #18 feature values at every well and candidate.

Feature values travel as one base64 character per value: z (per survey) clipped to [-4, 3.875] in steps of 1/8,
for the union of well and candidate traces sorted by (il, xl), 8 values per trace.
  python experiments/eval21_inputs.py pack SURVEY OUT_STRING.txt     (local: from the #18 maps)
  python experiments/eval21_inputs.py build EVAL20.json STRING.txt OUT_EVAL21.json
"""
import hashlib, json, sys
import numpy as np

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
K = 8
FEATS = {"parihaka": "/tmp/apf_h20/attributes_ssl", "f3": "/tmp/f3/attributes_ssl"}


def points(e):
    P = set()
    for v in e["wells"].values(): P |= set(zip(v["il"], v["xl"]))
    for v in e["folds"].values(): P |= set(zip(v["c_il"], v["c_xl"]))
    return sorted(P)


def pack(name):
    e = json.load(open(f"/tmp/pfn20/eval20_{name}.json"))
    maps = np.stack([np.load(f"{FEATS[name]}/ssl_pc{k + 1}.npy") for k in range(K)]).astype(np.float64)
    maps = (maps - maps.mean((1, 2), keepdims=True)) / maps.std((1, 2), keepdims=True)
    P = np.array(points(e)); v = maps[:, P[:, 0], P[:, 1]].T                     # (n_points, K)
    q = np.clip(np.round((v + 4) * 8), 0, 63).astype(int)
    return "".join(A[x] for x in q.ravel())


def build(e, s):
    P = points(e); assert len(s) == len(P) * K, (len(s), len(P))
    z = (np.array([A.index(ch) for ch in s]) / 8 - 4).reshape(len(P), K).round(3)
    look = {p: z[i].tolist() for i, p in enumerate(P)}
    e = dict(e)
    e["feat_wells"] = {k: [look[p] for p in zip(v["il"], v["xl"])] for k, v in e["wells"].items()}
    e["feat_cands"] = {f: [look[p] for p in zip(v["c_il"], v["c_xl"])] for f, v in e["folds"].items()}
    return json.dumps(e, separators=(",", ":"))


if __name__ == "__main__":
    if sys.argv[1] == "pack":
        s = pack(sys.argv[2]); open(sys.argv[3], "w").write(s); print("FEATSTR", sys.argv[2], len(s), hashlib.md5(s.encode()).hexdigest()[:12])
    else:
        e = json.load(open(sys.argv[2])); s = open(sys.argv[3]).read().strip(); out = build(e, s)
        open(sys.argv[4], "w").write(out); print("INPUTS21", hashlib.md5(out.encode()).hexdigest()[:12])
