# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.353 | 1.142 | 0.347 | 0.418 | 0.11 | 131/348 | 83.2 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (np19c): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 101 | 0.04 | 0.29 |
| 0.1-0.2 | 76 | 0.15 | 0.38 |
| 0.2-0.3 | 28 | 0.24 | 0.21 |
| 0.3-0.4 | 12 | 0.35 | 0.17 |
| 0.4-0.5 | 21 | 0.45 | 0.14 |
| 0.5-0.6 | 16 | 0.55 | 0.31 |
| 0.6-0.7 | 18 | 0.65 | 0.22 |
| 0.7-0.8 | 18 | 0.77 | 0.17 |
| 0.8-0.9 | 24 | 0.85 | 0.21 |
| 0.9-1.0 | 34 | 0.96 | 0.06 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0234 [-0.1146, +0.0610]
- lineament_between_candidate_and_nearest_well: -0.0555 [-0.0640, +0.0310]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**np19c minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0387 [-0.1119, +0.0535]
- lineament_between_candidate_and_nearest_well: -0.0343 [-0.0501, +0.0238]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
