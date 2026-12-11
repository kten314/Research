# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.307 | 0.997 | 0.286 | 0.488 | 0.17 | 88/348 | 71.0 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (np19c): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 139 | 0.03 | 0.24 |
| 0.1-0.2 | 67 | 0.14 | 0.37 |
| 0.2-0.3 | 30 | 0.25 | 0.30 |
| 0.3-0.4 | 24 | 0.35 | 0.12 |
| 0.4-0.5 | 12 | 0.44 | 0.33 |
| 0.5-0.6 | 9 | 0.56 | 0.11 |
| 0.6-0.7 | 15 | 0.65 | 0.40 |
| 0.7-0.8 | 16 | 0.74 | 0.31 |
| 0.8-0.9 | 13 | 0.86 | 0.00 |
| 0.9-1.0 | 23 | 0.95 | 0.04 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0316 [-0.1233, +0.0850]
- lineament_between_candidate_and_nearest_well: -0.0465 [-0.0910, +0.0388]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**np19c minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0346 [-0.0498, +0.0883]
- lineament_between_candidate_and_nearest_well: +0.0116 [-0.0211, +0.0398]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
