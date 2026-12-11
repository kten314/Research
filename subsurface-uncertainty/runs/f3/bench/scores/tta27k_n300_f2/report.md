# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.031 | 0.132 | 0.038 | 0.976 | 1.00 | 85/348 | 5.8 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (tta27k): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 222 | 0.01 | 0.03 |
| 0.1-0.2 | 19 | 0.15 | 0.05 |
| 0.2-0.3 | 20 | 0.24 | 0.00 |
| 0.3-0.4 | 2 | 0.35 | 0.00 |
| 0.4-0.5 | 4 | 0.46 | 0.50 |
| 0.6-0.7 | 2 | 0.64 | 0.50 |
| 0.7-0.8 | 2 | 0.72 | 1.00 |
| 0.8-0.9 | 4 | 0.86 | 0.75 |
| 0.9-1.0 | 73 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0101 [-0.0271, +0.0102]
- lineament_between_candidate_and_nearest_well: +0.0081 [-0.0222, +0.0389]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**tta27k minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0037 [-0.0992, +0.0444]
- lineament_between_candidate_and_nearest_well: +0.0082 [-0.0536, +0.0407]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
