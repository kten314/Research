#!/usr/bin/env python3
"""REGISTRY #32: the #18 label-free encoder recipe (ssl_encoder.py, frozen settings and seed) retrained on Kaggle on the raw
seismic of all three surveys, then embedded on Penobscot -> PEN_DIR/attributes_ssl/ssl_pc1..8.npy.

Inputs as in #18: Parihaka = its evaluation window (samples 320-600 of the full volume, as the #18 file window_320_600_f16.npy),
F3 = the whole assembled volume (re-downloaded and checked by the #15 notebook code), Penobscot = pen_seismic.npy over the
#32 window.   python experiments/ssl32.py PEN_DIR
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))


def main(pen):
    pen = Path(pen); work = Path("/tmp/ssl32"); work.mkdir(parents=True, exist_ok=True)
    import c26_real
    sets, code = c26_real.kaggle_sets()                                  # downloads/assembles F3 into /tmp/f3_work if needed
    f3 = Path("/tmp/f3_work/f3_seismic.npy"); assert f3.exists(), f3
    pw = work / "parihaka_w.npy"
    if not pw.exists():
        from parihaka_audit import load_array, to_il_xl_z
        src = next(Path("/kaggle/input").rglob("parihaka_data_train.npz"))
        v = to_il_xl_z(load_array(str(src)), "auto", []); np.save(pw, np.asarray(v[:, :, 320:600], np.float16)); del v
    import hashlib
    print('PARIHAKA_WINDOW md5', hashlib.md5(pw.read_bytes()).hexdigest()[:12], '(#18 file: 40551ec20cd3)', flush=True)
    z0, z1 = json.loads((pen / "pen_rules.json").read_text())["window"]
    surveys = [f"parihaka={pw}:0:280", f"f3={f3}:0:255", f"penobscot={pen / 'pen_seismic.npy'}:{z0}:{z1}"]
    out = pen / "ssl32"
    if not (out / "encoder.pt").exists():
        subprocess.run([sys.executable, str(ROOT / "ssl_encoder.py"), "train", *sum([["--survey", s] for s in surveys], []),
                        "--out", str(out), "--threads", "4"], check=True)
    subprocess.run([sys.executable, str(ROOT / "ssl_encoder.py"), "embed", "--model", str(out / "encoder.pt"), "--survey", surveys[2],
                    "--out", str(pen / "attributes_ssl"), "--threads", "4"], check=True)
    print("SSL32 DONE", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
