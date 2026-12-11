# Phase 1 data audit

Code for Phase 1 of the geology-aware uncertainty project. The decision it serves is in the
project doc `claude/decision-spec.md`; `phase1.toml` holds that spec's parameters.

## Where things are (2026-12-11)
Every experiment is registered in `experiments/REGISTRY.md` (numbers below are its rows) before it runs, and every
result is reported there. Old experiment code stays in place, unchanged, so each registry row can be re-run; the
table says what is current and what is retired. Write-ups of the results are in `docs/`.

| Role | Files |
|---|---|
| **Benchmark and scoring (current)** | `parihaka_audit.py`, `wells.py` (`random`, `cross_fault`, `campaign` #34), `scoring.py`, `pool_scores.py`, `baseline_ik.py` (`ik_mapblk`, the wells-only kriging reference), `seismic_attributes.py`, `phase1.toml`, `f3_template.toml` |
| **Second dataset, F3** (#14) | `experiments/f3_prepare.py`, `experiments/f3_min.toml`, `experiments/f3_wells_content_md5.txt` |
| **B2′, the current model** (#23; frozen for the blind test) | `pfn23.py` (imports `pfn20.py` (B1, #20) and `pfn21.py` (#21)), `prior4.py`, `prior5.py`; inputs `experiments/eval20_inputs.py`, `eval21_inputs.py`; transfer/scoring `experiments/decode20.py`, `unet_score_local.py`. Weights `run23/pfn.pt` (sha256 6c7c34eabacf) live on Kaggle, not in git |
| **Seismic-aware geostatistics rivals** (#35; frozen for the blind test) | `experiments/riv35.py` (trend kriging, collocated cokriging/cosimulation, attribute ML, CV-chosen best) |
| **Step E: B2′ as the cosimulation secondary** (#36; registered, not yet run) | `experiments/cos36.py` (`cckb36` = `cck35` with secondary logit P_B2′; `inputs` → `b2` on Kaggle → `all` → `gate`) |
| **Realistic well placement** (#34) | `experiments/camp34.py` |
| **Label-free seismic features** (#18, #32) | `ssl_encoder.py`, `sim3.py`, `sim3_features.py` (encoder weights in `runs/ssl18/`), `experiments/ssl32.py` |
| **Gates and diagnostics** | `experiments/gates.py`, `diag22.py`, `diag24_*.py`, `ssl_diag18.py`, `coverage19.py`, `scaling_*.py` |
| **C1 diffusion generator** (#26–#31; failed its gate, kept as the wildcard for volume ranges) | `c26.py`, `experiments/c26_real.py`, `c26_pack.py`, `c26_score_local.py`, `c28.py`, `c29.py`, `c31.py` |
| **Third survey screen** (#32–#33; Penobscot rejected by its rule) | `experiments/pen32.py`, `pen33.py` |
| Retired: other B variants (#21, #25, #27) | `pfn25.py`, `prior6.py`, `experiments/prior_check*.py`, `experiments/tta27.py` |
| Retired: U-Net line (#9, #10, #15) | `notebooks/unet_ensemble*.{py,ipynb}`, `notebooks/kaggle_unetcf_as_typed.py`, `notebooks/make_kaggle_*.py`, `experiments/patch15_cell.py` |
| Retired: cross-survey synthetic line (#17) | `synthetic_lab.py`, `synthetic_lab2.py`, `realism_check.py`, `realism2.py`, `realism/`, `notebooks/xsurv.py`, `experiments/xsurv_score.py`, `experiments/realism17/` |
| Retired: neural-process line (#19), early kriging variants (#11–#13, #16) | `np19.py`, `stack_models.py`, `geo_distance.py`, `kriging_recal.py`, `ml_drift.py` |
| **Early data audits** (Phase 1) | `run_audit.py`, `parihaka_audit.ipynb`, `volve_audit.py` + `audit_volve/` (Volve rejected: no usable labels), `wells_in_survey.py`, `audit_parihaka*/` |
| **Results** | `runs/`: per-run scores (`scores.json`, `candidates.csv`) for every arm on the random-well benchmark (`runs/ik_parihaka/scores`, `runs/f3/bench/scores`), campaign wells (`runs/camp34`), #35 rivals (`runs/riv35`), #30 (`runs/c30`) |

Large data (`data/`, `data_f3/`, `*.npy`, `*.npz`) is git-ignored and re-creatable from the steps below. Data sources:
Parihaka (SEG/AIcrowd release via Mendeley 10.17632/gnvyh3msrj.1), F3 Netherlands (Alaudah et al. 2019, Zenodo 3755060;
Mendeley 10.17632/gnvyh3msrj.1, CC BY 4.0), Penobscot (Baroni et al., Zenodo 3924682, CC BY 4.0), Volve (Equinor licence:
no resale, attribute).

### Data-audit and benchmark scripts (Phase 1)
| Script | Answers |
|---|---|
| `parihaka_audit.py` | Shape/axis/label sanity, amplitude health, facies by depth (→ evaluation window), sand-prone thickness (→ H), connected-body success base rates for an (H, A) sweep, coherence-based discontinuity map, frozen 4×4 block holdout with buffers and balanced folds |
| `volve_audit.py` | LAS inventory, curve-family coverage per well, which wells can serve as net-reservoir truth, net thickness / N/G in the Hugin Fm. |
| `wells_in_survey.py` | Which NZP&M open-file wells fall inside or near the Parihaka outline |
| `synthetic_lab.py` | Phase 2 truth lab: 3D geology with known faults, channels and a pinch-out, forward-modelled seismic, exact truth volumes |
| `wells.py` | Pseudo-wells for one fold, only outside its test blocks + buffer; `random` or `cross_fault` placement |
| `scoring.py` | Grades a model (realizations or probability cube) on one fold: Brier, ECE, AUC, top-k, regret at C, voxel metrics, thesis test; scores prior / nearest-well / oracle references alongside |
| `pool_scores.py` | Pools scoring runs across folds and realizations for the thesis test |
| `baseline_ik.py` | Wells-only benchmark (`--mode map`, official; `--mode voxel` for comparison) and the seismic-conditioned baseline (`--mode map --attributes DIR`: regression kriging with seismic attributes, chosen per fold by leave-one-well-out) |
| `seismic_attributes.py` | Attribute maps over the window (RMS, bright-sample count, bright-sample centre time, envelope-peak time); numpy only, chunked |
| `realism_check.py` | Same statistics on synthetic and real volumes, to measure the synthetic-to-real gap |
| `experiments/*.sh` | Reproducible experiment drivers (synthetic ensemble, Parihaka folds) |
| `tests/make_synthetic.py` | Small synthetic stand-ins used to test the above |

## Quick start (Parihaka)
```bash
cd subsurface-uncertainty
python3 -m pip install -r requirements.txt
python3 run_audit.py          # downloads ~2.3 GB once, then runs the audit
```
Or open `run_audit.py` in IDLE and press F5 (it offers to install missing packages).
On Kaggle/Colab use `parihaka_audit.ipynb`. Results land in `audit_parihaka/` and `audit_parihaka.zip`.

## Setup
```bash
pip install numpy scipy matplotlib lasio      # + segyio for SEG-Y input
```
Python ≥ 3.11 (uses `tomllib`).

## 1. Parihaka
Get the seismic + Chevron label volumes (SEG 2020 ML workshop release; also on Mendeley Data,
doi 10.17632/gnvyh3msrj.1, CC BY 4.0 per that record — labels CC BY-SA 4.0 per the SEG page).
```bash
python parihaka_audit.py --seismic data_train.npz --labels labels_train.npz \
    --config phase1.toml --out audit_parihaka
```
- `.npz` with several arrays: add `--seismic-key data --labels-key labels` (names as stored).
- Memory: about 6–7 GB peak at full resolution; `--cc-stride 2` cuts the connectivity step ~4×.
  Runtime: a couple of minutes on a laptop.
- **First thing to check:** the "Check these first" section. `axis_order = "auto"` assumes the
  longest axis is time; confirm on a section, then set it explicitly in `phase1.toml`.

Outputs in `audit_parihaka/`: `report.md`, `audit.json`, `blocks.csv`, `split.json` (frozen split +
hash), `class_profile.png`, `sand_map.png`, `discontinuity_map.png`, `base_rate.png`, and the
per-trace maps as `.npy`.

**Then decide** (and write back into `phase1.toml` and the spec): `eval_window_samples` from
`class_profile.png`; `net_thickness_samples` (H) and `min_footprint_traces` (A) from the base-rate
table so the base rate is ~0.2–0.5; `well_cost`. Re-run once so `split.json` reflects the final values.

## 2. Volve
Download the well-log folder from Equinor's Volve data village (Equinor Open Data Licence: research
use is fine, no resale). A formation-tops CSV makes the numbers meaningful (Hugin interval only):
```bash
python volve_audit.py --las-dir Volve/Well_logs --tops volve_tops.csv \
    --tops-well-col Well --tops-surface-col Surface --tops-md-col MD --out audit_volve
```
Surface names must match `target_top` / `target_base` in `phase1.toml`. Without `--tops` the
report warns and uses whole-log intervals. Only LAS is read; DLIS files are counted and listed.

## 3. NZP&M wells near Parihaka (manual + script)
1. On the NZP&M geodata portal, export wells in the area (name, x, y in NZTM2000) → `nzpam_wells.csv`
   with columns `well,x,y`.
2. Take the survey corner coordinates from the Parihaka acquisition/processing report (PR3460)
   → `parihaka_outline.csv` with columns `x,y`.
3. `python wells_in_survey.py --wells nzpam_wells.csv --outline parihaka_outline.csv --margin 2000`

## 4. Synthetic truth lab (Phase 2)
```bash
python synthetic_lab.py --out synth --n 4 --scenario faulted --seed 1   # ~4 s per 160x160x256 volume
python parihaka_audit.py --seismic synth/faulted_r000/seismic.npy --labels synth/faulted_r000/labels.npy \
    --config synth/faulted_r000/audit.toml --out synth/faulted_r000/audit
```
Scenarios: `easy` (no faults), `faulted` (3 normal faults, 8-20 samples throw), `pinchout` (1 fault, sheet-sand
wedge thinning below tuning), `noisy` (faults + strong noise, fault-zone imaging damage, a gas-cloud dim zone),
`parihaka_like` (thick, well-resolved, moderately bright reservoir with a regional trend, 35 Hz; H = 20).
**`noisy` and `parihaka_like` are held out**: never used to tune or select models, only for final tests.
The generator is version-tagged in git (`synth-gen-v1`); a change needs a new tag and a re-run of every result.
Each realization folder holds `seismic.npy`, `labels.npy` (0 mudstone, 1 channel sand, 2 sheet sand,
3 basement), `porosity.npy`, `fault_block.npy` (fault compartment id), `fault_zone.npy`,
`imaging_quality.npy`, `meta.json` (all geometry) and `audit.toml` (ready for `parihaka_audit.py`).
Geometry assumes 1 time sample (4 ms) = 0.4 trace spacings, so fault dips are realistic (55-75 deg).

## 5. Conditioning wells and scoring
```bash
d=synth/faulted_r000
python wells.py --labels $d/labels.npy --config $d/audit.toml --split $d/audit/split.json --fold 0 \
    --n 16 --mode cross_fault --fault-block $d/fault_block.npy --porosity $d/porosity.npy --out $d/wells_f0.npz
# ... your model writes realizations (R, il, xl, z) or a probability cube (il, xl, z) ...
python scoring.py --labels $d/labels.npy --config $d/audit.toml --split $d/audit/split.json --fold 0 \
    --wells $d/wells_f0.npz --fault-block $d/fault_block.npy --quality $d/imaging_quality.npy \
    --realizations my_realizations.npy --name my_model --out scores/my_model_r000_f0
python pool_scores.py --runs scores/my_model_* --model my_model --out scores/my_model_pooled \
    --ref-runs scores/ik_map_* --ref-model ik_map     # paired comparison against the map benchmark
```
Hand in **realizations** whenever possible: P(success) is then computed with the full rule
(thickness + connectivity). A probability cube is scored assuming independent voxels, without
connectivity, and the report says so. In the thesis test, read the `<model> minus nearest` rows:
they cancel location effects; the thesis predicts negative fault and imaging coefficients there.

## 6. Baselines
```bash
MODE=map bash experiments/baseline_ik_synthetic.sh runs/ik_synthetic 3 16   # ~7 min; MODE=mapseis / voxel for the others
bash experiments/baseline_ik_parihaka.sh data/parihaka_full/parihaka_labels_train.npz audit_parihaka_full \
     runs/ik_parihaka 15 16                                          # 4 folds of the frozen split, 15 wells each
```
Results pool into `runs/.../pooled_*/report.md`. Realizations are deleted after scoring (large, re-creatable).
`scoring.py --lineament audit_parihaka_full/lineament_map.npy` adds the Parihaka fault proxy: whether the
straight path from a candidate to its nearest well crosses >= 3 high-lineament traces.

## 7. 3D U-Net ensemble (Kaggle GPU)
`notebooks/unet_ensemble.ipynb` (source: `notebooks/unet_ensemble.py`; regenerate with
`python notebooks/py2nb.py notebooks/unet_ensemble.py notebooks/unet_ensemble.ipynb`).
Per test fold: trains N_MEMBERS 3D U-Nets on seismic -> facies, using labels only outside the test blocks + buffer and
outside two validation blocks; Platt-calibrates each member on the validation blocks; draws P-field realizations
from each member; scores them with `scoring.py`; pools and pairs against the map benchmark (5/15/40/300 wells) and
the seismic-attribute baseline.

Kaggle dataset = three files: `data/parihaka_full/parihaka_data_train.npz`, `parihaka_labels_train.npz`, and
`kaggle/phase1_kaggle.zip` (code, split, lineament map, pseudo-wells, benchmark scores), rebuilt with:
```
python notebooks/make_kaggle_bundle.py --config phase1.toml --split-dir audit_parihaka_full --wells runs/ik_parihaka \
    --bench map=runs/ik_parihaka/scores/n map=runs/ik_parihaka/scores/map_n mapseis=runs/ik_parihaka/scores/mapseis_n \
    --out kaggle/phase1_kaggle.zip
```
Smoke test on CPU: `PHASE1_SMOKE=1 PHASE1_INPUT=<folder with the three files> PHASE1_WORK=/tmp/w python notebooks/unet_ensemble.py`.

## Tests
```bash
python tests/make_synthetic.py /tmp/syn
python parihaka_audit.py --seismic /tmp/syn/seismic.npy --labels /tmp/syn/labels.npy --out /tmp/syn/ap
python volve_audit.py --las-dir /tmp/syn/volve_las --tops /tmp/syn/tops.csv --out /tmp/syn/av
```
The synthetic volume has one normal fault, two channels, a canyon and an MTD; the audit should flag
the fault-crossed blocks as high-discontinuity. (It is too small for the default 32-trace buffer and
will say so; that warning is expected.)

## Known limits
- Fault flags use `lineament_map`: the 95th percentile over depth of local coherence contrast. On synthetic
  volumes with known faults it separates fault columns with AUC ~0.7-0.8 (the depth-mean map scored 0.23).
  It is still a proxy, not a fault interpretation, and it is relative: a fault-free volume still flags its
  top quarter of blocks. Leave-fault-block-out waits for real fault picks (or uses `fault_block.npy` on synthetic data).
- Connected-body footprints under `--cc-stride > 1` are approximate.
- GR-only Volve wells use a whole-log GR index with no porosity cutoff: marked "partial".
