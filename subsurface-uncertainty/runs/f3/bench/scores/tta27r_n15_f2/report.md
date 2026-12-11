# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.067 | 0.229 | 0.097 | 0.972 | 0.96 | 120/348 | 18.8 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (tta27r): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 173 | 0.04 | 0.01 |
| 0.1-0.2 | 23 | 0.15 | 0.13 |
| 0.2-0.3 | 19 | 0.25 | 0.11 |
| 0.3-0.4 | 13 | 0.34 | 0.00 |
| 0.4-0.5 | 10 | 0.44 | 0.00 |
| 0.5-0.6 | 22 | 0.55 | 0.36 |
| 0.6-0.7 | 16 | 0.65 | 0.31 |
| 0.7-0.8 | 16 | 0.75 | 0.81 |
| 0.8-0.9 | 20 | 0.86 | 1.00 |
| 0.9-1.0 | 36 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0401 [-0.0170, +0.0776]
- lineament_between_candidate_and_nearest_well: +0.0097 [-0.0024, +0.0301]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**tta27r minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0248 [-0.0289, +0.0803]
- lineament_between_candidate_and_nearest_well: +0.0309 [-0.0014, +0.0454]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
