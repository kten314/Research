# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.205 | 0.611 | 0.093 | 0.490 | 0.24 | 23/334 | 56.4 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (np19apu): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 25 | 0.08 | 0.32 |
| 0.1-0.2 | 84 | 0.15 | 0.25 |
| 0.2-0.3 | 125 | 0.25 | 0.27 |
| 0.3-0.4 | 77 | 0.35 | 0.25 |
| 0.4-0.5 | 17 | 0.43 | 0.24 |
| 0.5-0.6 | 4 | 0.52 | 0.00 |
| 0.6-0.7 | 2 | 0.65 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0165 [-0.1015, +0.0834]
- lineament_between_candidate_and_nearest_well: -0.0079 [-0.0136, +0.0235]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**np19apu minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0146 [-0.0577, +0.0584]
- lineament_between_candidate_and_nearest_well: -0.0058 [-0.0099, +0.0120]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
