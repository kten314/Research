#!/usr/bin/env python3
"""REGISTRY #36, Kaggle side: the frozen B2' (pfn23, run23/pfn.pt) on (a) the whole 20-trace candidate lattice (stored as deltas along the sorted lattice, mod 256) and
(b) out-of-fold at each well (conditioned only on wells outside that well's CV block and its buffer: the
leave-one-block-out folds of baseline_ik.block_folds), for every run of both well sets. Inputs are the #23 (random) and
#34 (campaign) eval21 files already on Kaggle. Output per survey: zlib+base64 of [4-byte header length, JSON header, per run: lattice deltas then out-of-fold P per well (uint8, 255 = none)], printed as checksummed lines.
  python b2grid36.py CKPT OUT_DIR
"""
import base64, hashlib, json, sys, zlib
import numpy as np, torch
sys.path.insert(0, "/kaggle/working/pfn20")
import pfn23
BLOCKS = {"parihaka": {"buf": 32, "b": [[0, 195, 0, 147], [0, 195, 147, 295], [0, 195, 295, 442], [0, 195, 442, 590], [195, 391, 0, 147], [195, 391, 147, 295], [195, 391, 295, 442], [195, 391, 442, 590], [391, 586, 0, 147], [391, 586, 147, 295], [391, 586, 295, 442], [391, 586, 442, 590], [586, 782, 0, 147], [586, 782, 147, 295], [586, 782, 295, 442], [586, 782, 442, 590]]}, "f3": {"buf": 32, "b": [[0, 150, 0, 225], [0, 150, 225, 450], [0, 150, 450, 675], [0, 150, 675, 901], [150, 300, 0, 225], [150, 300, 225, 450], [150, 300, 450, 675], [150, 300, 675, 901], [300, 450, 0, 225], [300, 450, 225, 450], [300, 450, 450, 675], [300, 450, 675, 901], [450, 601, 0, 225], [450, 601, 225, 450], [450, 601, 450, 675], [450, 601, 675, 901]]}}
INPUTS = {"random": "/kaggle/working/pfn20/eval21_{}.json", "campaign": "/kaggle/working/camp34/eval21c_{}.json"}


def u8(p):
    return np.clip(np.round(np.asarray(p) * 254), 0, 254).astype(np.uint8)


def main(ckpt, out):
    model = pfn23.PFN23(); model.load_state_dict(torch.load(ckpt, map_location="cpu")["model"]); model.eval()
    t = lambda x: torch.tensor(np.asarray(x), dtype=torch.float32)[None]
    for s in ("parihaka", "f3"):
        head, chunks = [], []
        for ws, pat in INPUTS.items():
            path = pat.format(s); raw = open(path, "rb").read(); inp = json.loads(raw); M, H = inp["M"], inp["H"]
            print("IN36", s, ws, hashlib.md5(raw).hexdigest()[:12], flush=True)
            pts = {}
            for f, c in inp["folds"].items():
                for il, xl, ft in zip(c["c_il"], c["c_xl"], inp["feat_cands"][f]):
                    pts[(il, xl)] = ft
            L = sorted(pts); q = t(np.array(L) / M); fq = t([pts[p] for p in L])
            B = BLOCKS[s]; buf = B["buf"]
            for key, r in sorted(inp["wells"].items()):
                il, xl = np.array(r["il"]), np.array(r["xl"]); W = np.column_stack([il, xl]) / M
                net = np.array(r["cnt"]) / H; fw = np.array(inp["feat_wells"][key])
                with torch.no_grad():
                    pg = torch.sigmoid(model(t(W), t(net), t(fw), q, fq))[0].numpy()
                cv = np.full(len(il), 255, np.uint8)
                for (i0, i1, x0, x1) in B["b"]:
                    ho = np.flatnonzero((il >= i0) & (il < i1) & (xl >= x0) & (xl < x1))
                    if ho.size == 0:
                        continue
                    tr = np.flatnonzero(~((il >= i0 - buf) & (il < i1 + buf) & (xl >= x0 - buf) & (xl < x1 + buf)))
                    if tr.size == 0:
                        continue
                    with torch.no_grad():
                        ph = torch.sigmoid(model(t(W[tr]), t(net[tr]), t(fw[tr]), t(W[ho]), t(fw[ho])))[0].numpy()
                    cv[ho] = u8(ph)
                g = u8(pg).astype(np.int16); d = np.diff(np.r_[0, g]) % 256                  # deltas along the sorted lattice
                head.append([f"{ws}/{key}", len(cv)]); chunks.append(d.astype(np.uint8).tobytes() + cv.tobytes())
        hj = json.dumps({"lattice": [len(L), L[0][0], L[0][1], L[-1][0], L[-1][1]], "runs": head}, separators=(",", ":")).encode()
        z = base64.b64encode(zlib.compress(len(hj).to_bytes(4, "big") + hj + b"".join(chunks), 9)).decode()
        open(f"{out}/b2grid36_{s}.b64", "w").write(z)
        print("OUT36", s, len(head), "runs", len(z), "chars", hashlib.md5(z.encode()).hexdigest()[:12], flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
