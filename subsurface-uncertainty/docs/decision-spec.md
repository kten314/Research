# Phase 1 decision spec — drill-target selection under reservoir-presence uncertainty

*v1.0, 2026-11-25 — **map benchmark now selects ranges by leave-one-block-out** (§15b); U-Net running on Colab (§9.4); split frozen (git tag `split-v1`, hash `4e8401c2d5e15e8f`); distance-only benchmark (§15); **seismic-attribute baseline and synthetic-data guardrails** (§13, §16; generator frozen as git tag `synth-gen-v1`). Machine-readable parameters live in `phase1.toml`; this doc explains them. Items marked **DECIDE** need an owner's call; items marked **ASSUMPTION** must be stated in any write-up.*

## 1. The decision
**Which candidate drill locations in a blind (held-out) area should be drilled?**

A model is useful if it assigns each candidate a probability of success that is (a) calibrated and (b) ranks candidates better than seismic-conditioned geostatistics, especially where a fault or other discontinuity separates the candidate from conditioning data.

Industry framing: this is the *reservoir presence* component of a prospect's geological chance of success, currently estimated largely by hand.

## 2. Unit of decision
- **Candidate** = a vertical well at a lattice point inside a test block, spacing `candidate_spacing_traces` (20 traces on Parihaka; 10 on the smaller synthetic volumes).
- **Evaluation window** = `eval_window_samples` = **[320, 600)** on Parihaka (Slope Valley occurs in samples 334–581); whole volume on synthetic data.
- Parihaka is time-migrated (4 ms). All thicknesses are in **samples** until a velocity model is introduced.

## 3. Success rule (binary outcome per candidate)
A candidate succeeds if the well penetrates **≥ H samples of reservoir** within the window, counting only reservoir voxels that belong to a **3D-connected body with map footprint ≥ A trace columns**.
- **H = 20 on Parihaka** (adopted v0.7, raised from 10). At H = 10, 78% of traces that hit Slope Valley succeed and most blocks are all-success or all-failure — the test reduced to locating one boundary. At H = 20: overall base rate **0.24**, success among traces that hit Slope Valley **0.49**.
- **H = 10 on the thin-channel synthetic scenarios** (base rate 0.20–0.28); **H = 20 on `parihaka_like`**. Set in each realization's `audit.toml`.
- `min_footprint_traces` = A = 25.

P(success) is computed from realizations with the full rule; a probability cube is scored assuming independent voxels and without connectivity (overconfident — see §15), and the report says so.

## 4. What counts as reservoir
### Parihaka — ASSUMPTION
Labels are one Chevron geoscientist's *seismic-facies* interpretation, not lithology. **Slope Valley only** = reservoir. Canyon System rejected (present in every trace). All Parihaka results are *agreement with the interpreter under this mapping*.

### Volve — real well truth (confirmed against Equinor)
1. **Equinor's `SAND_FLAG`** (Hugin: PHIF > 0.10 and VSH < 0.50, per the Volve CPI reports).
2. **VSH ≤ 0.50 and PHIF ≥ 0.10** where only VSH/PHIF exist (98.9% agreement with SAND_FLAG).
3. **Partial truth:** gamma-ray index ≤ 0.35 (~80% agreement) or clay-volume/total-porosity curves.

Hugin intervals from *Hugin Fm. VOLVE Top/Base* picks; no Hugin picks + a deeper pick = **absent**; only shallower picks = **not reached**.

## 5. Payoff
V = 1, **C = 0.4**. Drill if P(success) > 0.4. Parihaka base rate 0.24 → an uninformed model drills nothing. Payoff and regret vs. the oracle are reported.

## 6. Conditioning data
- **Parihaka:** pseudo-wells from labels outside the fold's test blocks and buffer; sweep **5 / 15 / 40** wells (`random`, seeded — identical wells across methods for paired comparison). Real NZP&M wells later (Arawa-1 lies under the survey).
- **Volve:** leave-one-well-out / leave-k-out on the 12 truth-ready wells; 6 partial wells as soft data only.
- **Synthetic:** `wells.py` `cross_fault` placement (half the wells across a fault from their nearest test column); `random` in the fault-free scenario.

## 7. Holdout design — FROZEN (split-v1)
- **Parihaka, full resolution (782 × 590 × 1006)**: 4 × 4 lateral blocks, 4 folds, 32-trace buffer. `audit_parihaka_full/split.json`, hash **`4e8401c2d5e15e8f`**, git tag `split-v1`.

| fold | test blocks | reservoir blocks | high-disc. blocks | candidates | base rate |
|---|---|---|---|---|---|
| 0 | B03, B20, B23, B32 | 1 | 1 | 266 | 0.22 |
| 1 | B10, B11, B12, B33 | 1 | 1 | 290 | 0.24 |
| 2 | B00, B13, B22, B30 | 2 | 1 | 273 | 0.25 |
| 3 | B01, B02, B21, B31 | 2 | 1 | 302 | 0.27 |

- **Lineament statistic** (fault flag): 95th percentile over depth of local coherence contrast (AUC 0.70–0.79 against known faults on synthetic volumes).
- No block has both reservoir and a high-discontinuity flag (lineaments centre/east, Slope Valley west) → the Parihaka thesis test runs at **candidate level** (48% of paths from reservoir traces cross a strong lineament).
- `--reuse-maps` re-derives H/A/C-dependent outputs without the seismic pass (verified to reproduce the split).

## 8. Metrics (implemented in `scoring.py` / `pool_scores.py`)
| Level | Metric | Purpose |
|---|---|---|
| Candidate (primary) | Brier, log loss, reliability table / ECE | Is P(success) calibrated? |
| Candidate | AUC; top-20% hit rate; payoff and regret at C/V | Does it pick better targets? |
| Voxel (secondary) | Brier, ECE on the reservoir indicator; CRPS on porosity (synthetic, to add) | Comparability with literature |
| Joint (secondary) | Connected reservoir volume per block vs. truth (to add) | Realism of joint uncertainty |
| **Thesis test** | Per-candidate squared error regressed on log-distance to nearest well, **fault-between** (synthetic: different fault compartment; Parihaka and synthetic: **lineament-between** = straight path to nearest well crosses ≥ 3 traces above the 90th lineament percentile) and imaging damage (synthetic); bootstrap over (run, block) | Does uncertainty track geology beyond distance? |

**Primary thesis read = the relative regression** (model error minus a reference model's error; `pool_scores.py --ref-runs/--ref-model`, normally against the map benchmark). The thesis predicts negative fault/lineament/imaging coefficients there. Every report also scores **prior**, **nearest** and **oracle** references, and a paired Δ Brier / Δ regret against the reference with bootstrap CIs.

## 9. Baselines (all scored identically, all hand in realizations)
1. **Distance-only benchmark (official): `baseline_ik.py --mode map`** — 2.5D mapping from wells only: kriged net-reservoir thickness (mean + kriging std × correlated Gaussian field, exact at wells) and kriged reservoir depth; each column's reservoir placed as one contiguous interval. Ranges chosen by **leave-one-block-out** cross-validation on the split's blocks (`--cv blocks`, grid 25–6400 traces), adopted v1.0 because it is at least as good at every well count (§15b); the leave-one-well-out results in §15–16 are kept as history. Best of the wells-only methods on both datasets.
2. `--mode voxel` — layer-wise indicator kriging + P-field simulation. Kept for comparison; fails on Parihaka (§15).
3. **Seismic-conditioned baseline: `baseline_ik.py --mode map --attributes DIR`** — the map benchmark with seismic attribute maps (`seismic_attributes.py`: RMS, bright-sample count, bright-sample centre time, envelope-peak time) as external drift for thickness and depth (regression kriging). Attributes chosen per fold by leave-one-well-out from {none, singles, pairs}; with few wells it often chooses none. Results §16.
4. **3D U-Net ensemble** (`notebooks/unet_ensemble.ipynb`, Kaggle GPU). **ASSUMPTION — information regime:** for test fold *f* it trains on dense facies labels outside fold *f*'s test blocks + buffer (the "interpreted neighbouring acreage" setting) and on seismic everywhere; two blocks of fold *f+1* (+ buffer) are held out of training for early stopping and Platt calibration. It does not use the pseudo-wells. Its information-matched wells-only reference is the **dense map benchmark** (300 pseudo-wells over the training area); the 40-well map is the stronger wells-only result and the bar to beat. Realizations: each member's calibrated P(reservoir) thresholded by a laterally correlated, column-constant uniform field (8 per member).
5. Later: U-Net conditioned on sparse wells only (pre-trained on synthetic tuning scenarios); MPS with seismic soft data if time allows.

## 10. Gate (end of Phase 3)
Proceed to the generative model only if, on held-out blocks **of real data**, the best ML method beats the best seismic-conditioned geostatistical baseline (and the map benchmark) on candidate Brier score **and** regret, with the improvement concentrated where geology rather than distance matters (negative fault/lineament/imaging coefficients in the relative regression). Synthetic results cannot pass the gate on their own. Otherwise pivot to the spatial calibration audit (option D).

## 11. Parihaka audit findings
- Full resolution 782 × 590 × 1006 (Mendeley 10.17632/gnvyh3msrj.1, from the SEG/AIcrowd release); labels 1-based; amplitude healthy.
- Class fractions: Slope Mudstone A 42%, Slope Mudstone B 29%, Basement/Other 15%, Canyon System 9%, MTD 4%, Slope Valley 1% (samples 334–581).
- **21 connected Slope Valley bodies.** Base rates: H=5 0.48, H=10 0.39, H=15 0.33, **H=20 0.24**, H=25 0.15, H=40 0.04.
- Slope Valley thickness where present (samples): p10 6, p25 11, p50 19, p75 26, p90 37. Its time varies widely: in one fold's wells, channel centres range from sample 425 to 553.
- Hugging Face mirror retired (every 4th inline).

## 12. Volve audit findings
**12 truth-ready + 6 partial of 19 wells** (F-11 is the shared top hole of F-11 A/B/T2). Per-well table in the v0.7 history / `audit_volve/report.md`. Horizontal wells: use N/G per pass. Only one Hugin-absent well.

## 13. Synthetic truth lab — guardrails
`synthetic_lab.py`: exact-truth volumes (faults, channels, pinch-out, imaging damage). Synthetic data is a **diagnostic**, not evidence that a method works on real data. Rules:
- **Frozen generator**: git tag `synth-gen-v1`. Any change to the generator needs a new tag and a re-run of every synthetic result. Adding `parihaka_like` left the existing scenarios byte-identical (hashes checked).
- **Tuning scenarios**: `easy`, `faulted`, `pinchout` — may be used for model development and selection.
- **Held-out scenarios**: `noisy` and `parihaka_like` — never used to tune or select anything; scored once, when a model is frozen. (Baseline numbers on `noisy` predate this rule; baselines are not tuned, so they stand.)
- **`parihaka_like`** is calibrated to Parihaka's statistics, not to any model's performance: channels 18–40 samples thick and 3× wider, 35 Hz wavelet, weaker sand impedance contrast, more noise, a regional thickness trend, H = 20.
- **Realism check** (`realism_check.py`) on every scenario, compared with Parihaka (§16).
- **Reporting**: Parihaka, Volve and synthetic results are reported separately and never pooled. Synthetic results explain *why* a method wins or loses; the gate (§10) is decided on real data.

## 14. Scoring harness
Validated against known answers (truth Brier 0; shifted/blurred truth AUC 0.96–0.99; DP matches Monte Carlo).

## 15. Distance-only benchmark results (2026-11-24)
All in `runs/` (pooled and per-fold reports); drivers in `experiments/`.

**Parihaka, split-v1 (1,131 candidates; same wells for every method):**

| wells | map benchmark Brier ↓ | AUC ↑ | top-20% hit ↑ | regret / candidate ↓ | nearest-well AUC | prior Brier |
|---|---|---|---|---|---|---|
| 5 | 0.147 | 0.75 | 0.60 | 0.101 | 0.56 | 0.235 |
| 15 | **0.096** | **0.93** | 0.79 | 0.069 | 0.59 | 0.192 |
| 40 | 0.080 | 0.94 | 0.82 | 0.049 | 0.63 | 0.184 |

Per fold (AUC): 5 wells 0.99 / 1.00 / **0.41** / **0.56**; 15 wells 0.98 / 0.99 / 0.95 / **0.67**; 40 wells 0.99 / 0.98 / 0.96 / 0.90.

- **Headroom is concentrated.** Parihaka's dominant signal is a smooth regional trend (thick in the west, absent in the east), so distance-only mapping already handles most candidates at 15+ wells (chosen ranges 800–3,200 traces = trend surfaces). The room for a seismic/geology-aware model is **sparse wells (5) — folds 2 and 3 are at chance — and fold 3 (B01, B02, B21, B31) at 15 wells**.
- **Voxel kriging fails on Parihaka**: 15 wells, Brier 0.220 (worse than the constant prior, 0.192), AUC 0.53, predicted zero success in 3 of 4 folds. Cause: channel time varies 425–553 between wells, so layer-wise kriging smears probability thin and no simulated column reaches H. Lesson: wells-only methods must work in a structural frame (mapping, or stratigraphic coordinates).
- **Range selection lesson**: choose ranges by leave-one-well-out error on the voxel indicators (voxel mode) or on thickness/depth (map mode), not on held-out success probability (nearly 0 or 1 whatever the range).

**Synthetic ensemble (4 scenarios × 3 volumes × 4 folds; 3,072 candidates; 16 wells, cross-fault where faults exist):**

| method | Brier ↓ | ECE ↓ | AUC ↑ | regret / candidate ↓ |
|---|---|---|---|---|
| map benchmark | 0.169 | 0.146 | 0.78 | 0.112 |
| voxel kriging | 0.176 | 0.079 | 0.75 | 0.140 |
| nearest well | 0.175 | 0.066 | 0.71 | 0.122 |
| prior | 0.224 | 0.121 | 0.48 | 0.191 |

By scenario (map AUC): easy 0.84, pinchout 0.86, noisy 0.73, **faulted 0.68** — faults are where distance-only mapping struggles most. Distance-only errors are larger across faults (nearest-well error +0.024 with a fault between candidate and well, CI excludes 0; map benchmark +0.024* with a lineament between).

**Dense map benchmark (300 pseudo-wells per fold):** Brier 0.105, AUC 0.92, regret 0.073 — *worse* than 40 wells. Leave-one-well-out picks short ranges (200–800 traces) when wells are dense, which suits predicting between neighbouring wells but not 60–130 traces into a blind block. A block-wise range selection would fix this; until then the 40-well map is the wells-only bar.

**Targets for the next models:** beat the map benchmark on Parihaka at 5 wells (AUC 0.75) and on fold 3 at 15 wells (AUC 0.67), and on synthetic `faulted` (AUC 0.68), with negative fault/lineament coefficients in the relative regression against the map benchmark.

## 15b. Block-CV map benchmark — official from v1.0 (2026-11-25)
Leave-one-well-out picks ranges for predicting between neighbouring wells; the test asks for prediction 60–130 traces into a blind block. Holding out whole blocks (each block's wells predicted from wells outside the block and its 32-trace buffer) matches the test. Same wells, candidates and seeds as before; reports in `runs/ik_parihaka/paired_mapblk_n*` and `paired_mapseisblk_n*`.

| wells | Brier ↓ | AUC ↑ | top-20% hit ↑ | regret / candidate ↓ | Δ Brier vs leave-one-well-out [95% CI] |
|---|---|---|---|---|---|
| 5 | 0.139 | 0.76 | 0.64 | 0.092 | −0.008 [−0.024, +0.004] |
| 15 | 0.090 | 0.94 | 0.84 | 0.062 | −0.006 [−0.016, +0.003] |
| 40 | 0.062 | **0.97** | 0.84 | 0.036 | −0.018 [−0.041, +0.001] |
| 300 | **0.055** | 0.96 | **0.88** | **0.031** | −0.050 [−0.096, −0.020] |

- The 300-well dense benchmark goes from worst to best: ranges now 1,600–6,400 traces.
- **Seismic attributes with block CV still add nothing**: Δ Brier vs the block-CV map +0.006 (5 wells), +0.043 [+0.001, +0.103] (15), +0.010 (40), 0 (300 — no attribute chosen in any fold).
- **The bar for the U-Net** (dense labels outside the test blocks): the 300-well block-CV map, Brier 0.055, regret 0.031, AUC 0.96.
- **Joint uncertainty of the benchmark is too narrow.** New joint metric (`scoring.py`): each test block's connected reservoir volume (samples per trace in bodies with footprint ≥ A) across the 16 realizations, against truth. 80% intervals cover the truth in **12%** of blocks at 5 wells, 44% at 15, 88% at 40 and 50% at 300 (16 blocks each; CRPS 5.5 / 3.7 / 2.2 / 1.7). Distance-only mapping gets the per-candidate probabilities roughly right but understates how wrong a whole block's volume can be — a second, independent target for a geology-aware model.

## 16. Seismic-attribute baseline and the synthetic-to-real gap (2026-11-24)
Paired against the map benchmark (same wells, same candidates; Δ < 0 = seismic baseline better; 95% CIs by bootstrap). Reports in `runs/ik_parihaka/paired_mapseis_n*` and `runs/ik_synthetic_mapseis/paired_*`.

| dataset | seismic baseline AUC | map AUC | Δ Brier | Δ regret / candidate |
|---|---|---|---|---|
| Parihaka, 5 wells | 0.73 | 0.75 | +0.008 [−0.004, +0.027] | +0.006 [−0.005, +0.025] |
| Parihaka, 15 wells | 0.84 | 0.93 | +0.041 [−0.002, +0.099] | +0.024 [−0.005, +0.065] |
| Parihaka, 40 wells | 0.94 | 0.94 | 0 (no attribute chosen in any fold) | 0 |
| Synthetic, tuning scenarios | 0.79 | 0.80 | +0.004 [−0.023, +0.033] | +0.000 [−0.018, +0.018] |
| Synthetic `faulted` | 0.76 | 0.68 | −0.026 [−0.071, +0.015] | −0.017 [−0.049, +0.013] |

- **Parihaka: simple attributes add nothing on average.** At 15 wells the thickness drift (bright-sample count) hurt fold 1 badly (AUC 0.99 → 0.71) while the depth drift (envelope-peak time) helped fold 3 (0.67 → **0.76**, past that target). At 5 wells there are too few wells to fit a drift reliably.
- **Synthetic: helps only where the faults are.** On `faulted` the seismic baseline beats the map (AUC 0.76 vs 0.68, top-20% hit 0.66 vs 0.52; the CI on Δ Brier includes 0); on `easy` and `pinchout` it is slightly worse.
- **Why seismic looks more useful on synthetic data — the main realism gap.** Correlation of attributes with true reservoir thickness, overall and *local* (after removing ~64-trace block means — the part that kriging from wells cannot already see):

| statistic | Parihaka | synthetic `faulted` | `parihaka_like` (2 volumes) |
|---|---|---|---|
| bright-sample count vs thickness, overall | +0.60 | +0.72 | +0.47 / +0.60 |
| bright-sample count vs thickness, **local** | **+0.16** | **+0.73** | +0.35 / +0.37 |
| median reservoir thickness (samples) | 19 | 8 | 20 / 5 |
| dominant frequency (Hz) | 34.8 | 19.5 | 38 / 31 |
| reservoir RMS contrast | 1.54 | 3.44 | 1.78 / 1.89 |
| lineament fraction in reservoir | 0.058 | 0.099 | 0.108 / 0.090 |

On the tuning scenarios amplitude tracks thickness locally almost perfectly; on Parihaka most of what amplitude says is the regional trend that wells already capture. `parihaka_like` sits between them. Consequences: (1) synthetic results will **overstate** what seismic adds; (2) a model that wins on Parihaka must use more than amplitude — reflector geometry, terminations, texture — which is what the interpreter used to draw the labels; (3) a synthetic win that does not appear on Parihaka is a realism failure to diagnose, not a result.

## Open items
- [x] Split frozen (`split-v1`); H, C, reservoir mapping, window adopted.
- [x] Volve truth (12 + 6 partial wells).
- [x] Pseudo-wells, scoring harness, pooling; repo under git.
- [x] Parihaka lineament-between covariate.
- [x] Distance-only benchmark on synthetic and Parihaka (5/15/40 wells).
- [x] Paired comparison and relative thesis regression against any reference (`pool_scores.py --ref-runs/--ref-model`).
- [x] Seismic-attribute baseline (regression kriging) on Parihaka and synthetic (§16).
- [x] Synthetic guardrails: generator frozen (`synth-gen-v1`), held-out `noisy` + `parihaka_like`, realism check (§13, §16).
- [ ] 3D U-Net ensemble (GPU; Kaggle) — trained on Parihaka training folds; synthetic tuning scenarios for pre-training or diagnosis only.
- [ ] Score the frozen model once on the held-out synthetic scenarios.
- [x] Joint connected-volume metric in `scoring.py` / `pool_scores.py` (CRPS on porosity still to add, synthetic only).
- [x] Leave-one-fold-out logistic stacking (`stack_models.py`) to test whether the U-Net adds to the map benchmark.
- [ ] Volve experiments (leave-one-well-out with the map benchmark).
- [ ] NZP&M wells inside Parihaka: deferred (RealMe login needed).
