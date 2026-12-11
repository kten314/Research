# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.129 | 0.432 | 0.290 | 0.967 | 0.94 | 135/348 | 22.8 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (tta27r): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 59 | 0.16 | 0.00 |
| 0.2-0.3 | 57 | 0.24 | 0.00 |
| 0.3-0.4 | 97 | 0.36 | 0.04 |
| 0.4-0.5 | 46 | 0.43 | 0.07 |
| 0.5-0.6 | 69 | 0.57 | 0.88 |
| 0.6-0.7 | 20 | 0.61 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0097 [-0.0039, +0.0557]
- lineament_between_candidate_and_nearest_well: -0.0040 [-0.0053, +0.0090]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**tta27r minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1296 [+0.0160, +0.1625] *
- lineament_between_candidate_and_nearest_well: -0.0052 [-0.0164, +0.0054]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
