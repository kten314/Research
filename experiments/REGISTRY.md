# Test-set registry — Parihaka split-v1

Every time a model's predictions on the **test folds** of split-v1 are looked at, it is logged here,
before the result is known where possible. The point: if we try many variants and report the best,
the test folds stop being a fair test. With this log, a reader can see how many looks there were.

## Rules
1. Design choices (architecture, channels, steps, calibration, P-field settings) are made on the
   **validation blocks** inside the training folds and on the synthetic **tuning** scenarios
   (`easy`, `faulted`, `pinchout`). Never on test-fold scores.
2. A variant is run on the test folds only after it is written down here with its settings.
3. All looked-at variants are reported, not only the best. The gate (decision spec §10) is decided on the
   variant registered as *final* before its test run, or with a multiple-comparison note if several were run.
4. Baselines are not tuned on test folds either; the one benchmark change (leave-one-block-out range
   selection, v1.0) was made because leave-one-well-out matches the wrong distances, and it is reported
   next to the old one.
5. Synthetic held-out scenarios (`noisy`, `parihaka_like`) are scored once, for the final variant.

## Log
| # | date | variant | settings | why | test result (pooled) |
|---|---|---|---|---|---|
| 1 | 2026-11-24 | map benchmark (LOO) 5/15/40 | `baseline_ik --mode map` | distance-only benchmark | §15 |
| 2 | 2026-11-24 | seismic-attribute RK 5/15/40 | `--attributes` | seismic baseline | §16 |
| 3 | 2026-11-25 | map benchmark, 300 wells (LOO) | dense information-matched | U-Net comparison | Brier 0.105, AUC 0.92 |
| 4 | 2026-11-25 | map benchmark, block CV, 5/15/40/300 | `--cv blocks` | LOO picks ranges for the wrong distances | §15b |
| 5 | 2026-11-25 | seismic-attribute RK, block CV | `--cv blocks --attributes` | same fix for the seismic baseline | §15b |
| 6 | 2026-11-25 | `unet` v1 (seismic only) | 3 members x 1200 steps, voxel Platt, P-field 8 | first network | As run: fold 2 had two diverged calibration fits (AUC 0.46, Brier 0.20; pooled AUC 0.70, Brier 0.165). After re-running fold 2 from the same saved networks with the bounded fit: pooled **Brier 0.148, AUC 0.78, ECE 0.056, regret 0.104**; vs block-CV map at 300 wells Δ Brier +0.093 [+0.053, +0.146]; at 5 wells +0.009 [−0.047, +0.070]. Per fold AUC 0.90 / 0.84 / 0.90 / 0.72. |
| 6b | 2026-11-25 | stack `unet` + block-CV map (300 and 40 wells) | leave-one-fold-out logistic stack | does the network add anything to kriging? | No: Δ Brier vs the map +0.021 [−0.000, +0.054] (300), +0.022 [+0.000, +0.051] (40) |
| 7 | 2026-11-25 18:40 (registered before running) | `unetc`: seismic + kriged maps from the 300 pseudo-wells as 4 extra input channels (each block's maps built without that block's wells), flip TTA, intercept-only recalibration on validation-block candidates | 3 members x 1200 steps, same seeds/P-field as v1 | Development evidence (synthetic `faulted`, 2 folds, 1 member x 300 steps, CPU): AUC unet 0.83 / 0.99, **unetc 0.94 / 0.99**, unetr (residual prior) 0.69 / 0.91 -> residual prior dropped, unetc registered as the next final candidate | Partial (Colab free allowance ran out at 20:27; resumes in a new session): fold 0 Brier 0.065, AUC 0.984; fold 1 Brier 0.121, AUC 0.917 (v1: 0.117/0.904, 0.139/0.842; block-CV 300-well map: 0.021/0.988, 0.027/0.980). Fold 2 member 0 saved. |
| 8 | 2026-11-25 21:10 (registered before running) | `unetcf`: as `unetc`, but validation = all 4 blocks of fold f+1 (+buffer) instead of the 2 with most reservoir; training on the remaining 2 folds (~35% of the survey instead of ~49%) | 3 members x 1200 steps, same seeds, run on Kaggle (T4) | fixes the validation-block flaw below (old pairs had success rate 0.44-0.54 vs 0.22-0.27 per fold, computed from fold f+1 labels only) | **Not run.** Its Kaggle commit (a *script*-type kernel) stayed queued for GPU twice (overnight, then 21:05-21:45) while a notebook-type kernel started at once; stopped 21:45. Superseded by #10 before any result was seen. |
| 9 | 2026-11-25 21:40 (registered before running) | **Scaling study** (exploratory; not used to pick a model): `unetcf` settings, 1 member per point, all 4 folds. Data: 25 / 50 / 100% of the training blocks (nested, seeded subsets; wells for the input maps restricted to the same area + validation fold) at 1200 steps. Compute: 300 / 1200 / 2400 steps at 100%. Kriging counterpart for each data point: block-CV map from every column on a 20-trace grid in the same labelled area + validation fold (`experiments/scaling_kriging_wells.py`) | SCALING_GRID = [(0.25,1200),(0.5,1200),(1.0,300),(1.0,1200),(1.0,2400)], SCORE_TAGS=['n15'] | trend lines of U-Net vs kriging with more data and more compute; every point reported | Running on Kaggle (notebook0cdc1ca52d v2, T4, started 21:24 EST, SOURCE CHECK 8d3ac42e7c28 = typed script). Kriging side running locally; d25 pooled: Brier 0.088 [0.030, 0.164], AUC 0.887. Analysis: `experiments/scaling_trends.py` (paired block bootstrap vs kriging at the same data %). |
| 10 | 2026-11-25 21:50 (registered before running) | `unetcwf`: as `unetcf`, plus **well-count-matched conditioning**: during training each patch gets the kriged maps of one of the 5/15/40/300-well sets (picked at random); each test fold is predicted once per well set from that set's maps and scored only against that set | 3 members x 1200 steps, same seeds, Kaggle T4, `WELL_MATCHED = True` | In `unetc` the network always saw the 300-well maps, so its 5/15/40-well rows were not like-for-like (more well information than the kriging they were compared with). This variant gives the curve the project asks about: Brier vs number of wells, U-Net and block-CV kriging on the same wells. Chosen on that design argument, not on test results (unetc folds 0-1 at 300 wells had been seen; no 5/15/40-well U-Net result with matched maps exists). Primary comparison, fixed now: pooled Δ Brier vs `ik_mapblk` at each of 5/15/40/300 wells with paired block-bootstrap 95% CIs; all four reported. Expected from v1 and #4: U-Net ahead at 5 wells, kriging ahead at 300. | — |

## Known design flaws (found during runs; fixed only in a newly registered variant, never in a running one)
- **Validation blocks chosen by most reservoir** (`unet` v1 and `unetc`): the two validation blocks are the two of
  fold f+1 with the most reservoir, chosen so voxel calibration has positives. That makes them unrepresentative:
  the candidate-level shift fitted on them pushed probabilities up on every fold (+0.43, +1.13), which hurts Brier on
  typical test blocks. Next variant: choose validation blocks by stratified rule (one reservoir-rich, one typical),
  or fit the shift on all blocks of fold f+1 outside the test buffer.
- **Well information at test time is not matched in #9**: the kriging counterpart uses every column on a 20-trace
  grid of the labelled area (hundreds of wells), while the U-Net's input maps are kriged from the 300 random
  pseudo-wells restricted to the same area (far fewer). The U-Net also trains on every labelled voxel of the area.
  So the two arms differ in what they see; the comparison favours kriging at inference and the U-Net in training.
  A matched follow-up would build the U-Net's input maps from the same grid-20 wells.
