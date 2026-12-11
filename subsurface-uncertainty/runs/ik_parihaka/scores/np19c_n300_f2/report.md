# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.209 | 0.665 | 0.152 | 0.657 | 0.33 | 60/273 | 43.2 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19c): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 144 | 0.03 | 0.17 |
| 0.1-0.2 | 34 | 0.14 | 0.18 |
| 0.2-0.3 | 16 | 0.25 | 0.56 |
| 0.3-0.4 | 19 | 0.36 | 0.32 |
| 0.4-0.5 | 23 | 0.44 | 0.43 |
| 0.5-0.6 | 13 | 0.53 | 0.31 |
| 0.6-0.7 | 12 | 0.66 | 0.42 |
| 0.7-0.8 | 5 | 0.75 | 0.20 |
| 0.8-0.9 | 6 | 0.83 | 0.17 |
| 0.9-1.0 | 1 | 0.94 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0509 [-0.0037, +0.0664]
- lineament_between_candidate_and_nearest_well: -0.0374 [-0.0574, +0.0010]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**np19c minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0300 [-0.0109, +0.0404]
- lineament_between_candidate_and_nearest_well: -0.0008 [-0.0343, +0.0301]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
