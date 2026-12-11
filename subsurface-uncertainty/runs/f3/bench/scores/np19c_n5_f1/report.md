# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.268 | 0.933 | 0.256 | 0.576 | 0.19 | 57/334 | 67.0 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (np19c): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 191 | 0.02 | 0.24 |
| 0.1-0.2 | 45 | 0.14 | 0.27 |
| 0.2-0.3 | 25 | 0.25 | 0.48 |
| 0.3-0.4 | 16 | 0.33 | 0.56 |
| 0.4-0.5 | 13 | 0.45 | 0.23 |
| 0.5-0.6 | 12 | 0.55 | 0.25 |
| 0.6-0.7 | 13 | 0.65 | 0.15 |
| 0.7-0.8 | 6 | 0.77 | 0.00 |
| 0.8-0.9 | 9 | 0.85 | 0.00 |
| 0.9-1.0 | 4 | 0.93 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0348 [-0.1741, +0.0446]
- lineament_between_candidate_and_nearest_well: +0.0027 [-0.0092, +0.0367]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**np19c minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0367 [-0.1303, +0.0195]
- lineament_between_candidate_and_nearest_well: +0.0048 [-0.0055, +0.0304]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
