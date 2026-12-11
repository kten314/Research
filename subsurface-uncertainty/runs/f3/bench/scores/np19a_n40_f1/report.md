# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.209 | 0.660 | 0.171 | 0.644 | 0.37 | 6/334 | 51.6 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (np19a): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 195 | 0.06 | 0.20 |
| 0.1-0.2 | 105 | 0.14 | 0.32 |
| 0.2-0.3 | 24 | 0.24 | 0.46 |
| 0.3-0.4 | 4 | 0.36 | 0.00 |
| 0.4-0.5 | 3 | 0.46 | 0.00 |
| 0.5-0.6 | 3 | 0.52 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0052 [-0.2082, +0.0941]
- lineament_between_candidate_and_nearest_well: +0.0402 [-0.0055, +0.0695]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**np19a minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0024 [-0.1505, +0.0607]
- lineament_between_candidate_and_nearest_well: +0.0263 [-0.0059, +0.0449]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
