# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.268 | 2.192 | 0.320 | 0.902 | 0.94 | 210/348 | 49.8 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (tta27k): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 105 | 0.00 | 0.01 |
| 0.1-0.2 | 22 | 0.16 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.33 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.00 |
| 0.5-0.6 | 2 | 0.50 | 0.00 |
| 0.6-0.7 | 17 | 0.64 | 0.00 |
| 0.7-0.8 | 21 | 0.75 | 0.05 |
| 0.8-0.9 | 32 | 0.85 | 0.00 |
| 0.9-1.0 | 134 | 1.00 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1948 [+0.0370, +0.2681] *
- lineament_between_candidate_and_nearest_well: -0.0223 [-0.0232, +0.0327]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**tta27k minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.3148 [+0.0804, +0.3565] *
- lineament_between_candidate_and_nearest_well: -0.0235 [-0.0317, +0.0297]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
