import hashlib
BLOCK = r'''WELLS_DIR = BUNDLE / "wells"
if DATASET == "f3":
    # F3 Netherlands facies benchmark (Alaudah et al. 2019, Zenodo 3755060; Mendeley redistribution 10.17632/gnvyh3msrj.1,
    # CC BY 4.0). Rebuilt here exactly as in the local run: same files, assembly order, config, audit and well code.
    import hashlib, urllib.request
    F3_FILES = {"F3_test1_labels.npy": ("892a43aa-2120-4ed8-9f23-624624d219dc", 35751128),
                "F3_test1_seismic.npy": ("c8468d09-9b04-4929-9bf8-fd24c679cb70", 286008128),
                "F3_test2_labels.npy": ("a54f0bb6-165a-4e54-9386-ac68b0ff7f55", 30651128),
                "F3_test2_seismic.npy": ("0ea732a0-4a0a-422f-8436-e9b8b2727005", 245208128),
                "F3_train_labels.npy": ("50586f98-4718-4afc-9687-c7d78f9bcdfe", 71680883),
                "F3_train_seismic.npy": ("554e0f3f-0fe1-4976-aac7-99984f5b688c", 573446168)}
    F3_SPLIT_HASH = "c306d22f0d28d145"
    F3_WELLS = {"wells_n15_f0.npz": "8db4702a3791", "wells_n15_f1.npz": "ddf13cd8b263", "wells_n15_f2.npz": "9151cc88312e", "wells_n15_f3.npz": "600007adee7e", "wells_n300_f0.npz": "58419020b991", "wells_n300_f1.npz": "85124aecf583", "wells_n300_f2.npz": "d1f8fb51f8bf", "wells_n300_f3.npz": "33c54183867b", "wells_n40_f0.npz": "fc7f937373f8", "wells_n40_f1.npz": "f5261f9c3413", "wells_n40_f2.npz": "8fa6e70cb7de", "wells_n40_f3.npz": "41c9f1076475", "wells_n5_f0.npz": "4e78f2259dd8", "wells_n5_f1.npz": "adb956d5a269", "wells_n5_f2.npz": "3a282f17495e", "wells_n5_f3.npz": "07c0c5bb30c5"}
    F3_TOML = '[decision]\ncandidate_spacing_traces = 20\neval_window_samples = [0, -1]\nnet_thickness_sweep_samples = [5, 10, 15, 20, 25, 40]\nmin_footprint_sweep_traces = [1, 25, 100, 400]\nnet_thickness_samples = 20\nmin_footprint_traces = 25\nsuccess_value = 1.0\nwell_cost = 0.4\n\n[parihaka]\nclass_names = ["Upper North Sea", "Middle North Sea", "Lower North Sea", "Rijnland/Chalk", "Scruff", "Zechstein"]\nsand_prone = ["Scruff"]\nmixed = []\naxis_order = "il,xl,z"\n\n[holdout]\ngrid = [4, 4]\nbuffer_traces = 32\nn_folds = 4\nmin_reservoir_share = 0.05\nseed = 20261124\ncoherence_trace_halfwidth = 1\ncoherence_window_samples = 11\n'   # minimal config: reproduces split c306d22f0d28d145 and the lineament map exactly
    F3_SRC = Path(os.environ.get("PHASE1_F3_SRC", "/tmp/f3_src")); F3_SRC.mkdir(parents=True, exist_ok=True)
    F3W = Path(os.environ.get("PHASE1_F3_WORK", "/tmp/f3_work")); F3W.mkdir(parents=True, exist_ok=True)
    for name, (fid, size) in F3_FILES.items():
        dst = F3_SRC / name
        if dst.exists() and dst.stat().st_size == size:
            continue
        url = f"https://data.mendeley.com/public-files/datasets/gnvyh3msrj/files/{fid}/file_downloaded"
        print(f"downloading {name} ({size / 1e6:.0f} MB) ...", flush=True)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(dst, "wb") as fo:
            shutil.copyfileobj(r, fo, 16 << 20)
        if dst.stat().st_size != size:
            raise RuntimeError(f"{name}: got {dst.stat().st_size} bytes, expected {size}")
    if not (F3W / "f3_labels.npy").exists():
        for kind, dt in (("seismic", np.float32), ("labels", np.uint8)):
            v = np.zeros((601, 901, 255), dt)   # test1 precedes train in inline; test2 continues in crossline
            v[:200, :701] = np.load(F3_SRC / f"F3_test1_{kind}.npy")
            v[200:, :701] = np.load(F3_SRC / f"F3_train_{kind}.npy")
            v[:, 701:] = np.load(F3_SRC / f"F3_test2_{kind}.npy")
            np.save(F3W / f"f3_{kind}.npy", v); del v
    (F3W / "f3.toml").write_text(F3_TOML)
    SEIS, LABS, CFG_PATH = F3W / "f3_seismic.npy", F3W / "f3_labels.npy", F3W / "f3.toml"
    if not (F3W / "audit" / "split.json").exists():
        r = subprocess.run([sys.executable, str(CODE / "parihaka_audit.py"), "--seismic", str(SEIS), "--labels", str(LABS),
                            "--config", str(CFG_PATH), "--out", str(F3W / "audit")], capture_output=True, text=True)
        if r.returncode: print(r.stdout[-2000:], r.stderr[-3000:]); raise RuntimeError("F3 audit failed")
    SPLIT_PATH, LIN_PATH = F3W / "audit" / "split.json", F3W / "audit" / "lineament_map.npy"
    got = json.loads(SPLIT_PATH.read_text()).get("hash")
    if got != F3_SPLIT_HASH: raise RuntimeError(f"F3 split hash {got} != {F3_SPLIT_HASH}")
    WELLS_DIR = F3W / "wells"; WELLS_DIR.mkdir(exist_ok=True)
    for wname, want in F3_WELLS.items():
        n, f = wname.split("_")[1][1:], wname.split("_")[2][1:].split(".")[0]
        wp = WELLS_DIR / wname
        if not wp.exists():
            r = subprocess.run([sys.executable, str(CODE / "wells.py"), "--labels", str(LABS), "--config", str(CFG_PATH),
                                "--split", str(SPLIT_PATH), "--fold", f, "--n", n, "--mode", "random", "--out", str(wp)],
                               capture_output=True, text=True)
            if r.returncode: print(r.stderr[-3000:]); raise RuntimeError("F3 wells failed")
        d = np.load(wp); h = hashlib.md5()
        for k in sorted(d.files): h.update(k.encode()); h.update(np.ascontiguousarray(d[k]).tobytes())
        if h.hexdigest()[:12] != want: raise RuntimeError(f"{wname}: content hash {h.hexdigest()[:12]} != {want}")
    print("F3 rebuilt: split hash", got, "| 16 well sets match the local run")'''
R = [('# Phase 1 - unetcwf (REGISTRY #10): well-count-matched conditioning, 3 members x 1200 steps. Source: phase1/notebooks/unet_ensemble.py', '# Phase 1 - unetcwf_f3 (REGISTRY #15): #10 unchanged, on F3. Source: phase1/notebooks/unet_ensemble.py'),
     ('SCORE_TAGS = None ', 'DATASET = "f3"                # "parihaka" (Phase1 Kaggle dataset) or "f3" (downloaded from Mendeley and rebuilt here)\nSCORE_TAGS = None '),
     ('+ ("f" if VAL_RULE == "fold" else ""))', '+ ("f" if VAL_RULE == "fold" else "") + ("_f3" if DATASET == "f3" else ""))'),
     ('LIN_PATH = BUNDLE / "split" / "lineament_map.npy"\n', 'LIN_PATH = BUNDLE / "split" / "lineament_map.npy"\n' + BLOCK + '\n'),
     ('s = np.asarray(seis_full[:, :, zp0:zp1], np.float32); del seis_full', 's = np.array(seis_full[:, :, zp0:zp1], np.float32); del seis_full  # copy: input may be a read-only float32 memmap'),
     ('W = np.load(wells_path or BUNDLE / "wells" / f"wells_n{COND_WELLS}_f{fold}.npz")', 'W = np.load(wells_path or WELLS_DIR / f"wells_n{COND_WELLS}_f{fold}.npz")'),
     ('sorted((BUNDLE / "wells").glob(f"wells_n*_f{fold}.npz"))', 'sorted(WELLS_DIR.glob(f"wells_n*_f{fold}.npz"))')]
c = open("/kaggle/working/unetcwf.py").read()
for o, n in R:
    assert c.count(o) == 1, o[:60]; c = c.replace(o, n)
open("/kaggle/working/unetcwf_f3.py", "w").write(c)
print("unetcwf_f3.py sha256", hashlib.sha256(c.encode()).hexdigest()[:16], "| SOURCE CHECK", hashlib.sha256(c.split(chr(10), 1)[1].rstrip().encode()).hexdigest()[:12])
