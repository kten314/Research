# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.307 | 0.977 | 0.287 | 0.449 | 0.17 | 95/348 | 74.8 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (np19c): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 123 | 0.03 | 0.25 |
| 0.1-0.2 | 75 | 0.14 | 0.37 |
| 0.2-0.3 | 33 | 0.24 | 0.27 |
| 0.3-0.4 | 22 | 0.35 | 0.18 |
| 0.4-0.5 | 15 | 0.44 | 0.20 |
| 0.5-0.6 | 17 | 0.56 | 0.24 |
| 0.6-0.7 | 14 | 0.64 | 0.36 |
| 0.7-0.8 | 14 | 0.75 | 0.21 |
| 0.8-0.9 | 17 | 0.84 | 0.00 |
| 0.9-1.0 | 18 | 0.94 | 0.06 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0123 [-0.0967, +0.1155]
- lineament_between_candidate_and_nearest_well: -0.0201 [-0.0604, +0.0796]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**np19c minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0187 [-0.0614, +0.1207]
- lineament_between_candidate_and_nearest_well: -0.0200 [-0.0603, +0.0364]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
