# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.127 | 0.411 | 0.149 | 0.904 | 0.67 | 108/273 | 18.4 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (tta27k): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 51 | 0.07 | 0.00 |
| 0.1-0.2 | 33 | 0.16 | 0.00 |
| 0.2-0.3 | 47 | 0.24 | 0.00 |
| 0.3-0.4 | 32 | 0.35 | 0.06 |
| 0.4-0.5 | 25 | 0.45 | 0.36 |
| 0.5-0.6 | 21 | 0.55 | 0.67 |
| 0.6-0.7 | 23 | 0.65 | 0.70 |
| 0.7-0.8 | 29 | 0.76 | 0.72 |
| 0.8-0.9 | 12 | 0.82 | 0.42 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0168 [-0.0445, +0.0241]
- lineament_between_candidate_and_nearest_well: -0.0280 [-0.0548, +0.0384]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**tta27k minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0527 [-0.0898, +0.0278]
- lineament_between_candidate_and_nearest_well: -0.0391 [-0.0709, +0.0240]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
