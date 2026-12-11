# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.072 | 0.239 | 0.061 | 0.960 | 0.96 | 58/334 | 17.4 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (unetcwf_f3): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 224 | 0.02 | 0.04 |
| 0.1-0.2 | 41 | 0.15 | 0.34 |
| 0.2-0.3 | 8 | 0.24 | 0.62 |
| 0.3-0.4 | 3 | 0.31 | 0.67 |
| 0.4-0.5 | 2 | 0.43 | 1.00 |
| 0.5-0.6 | 3 | 0.54 | 1.00 |
| 0.6-0.7 | 1 | 0.69 | 1.00 |
| 0.8-0.9 | 3 | 0.82 | 1.00 |
| 0.9-1.0 | 49 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0024 [-0.1321, +0.0786]
- lineament_between_candidate_and_nearest_well: +0.0200 [-0.0042, +0.0558]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**unetcwf_f3 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0052 [-0.0698, +0.0663]
- lineament_between_candidate_and_nearest_well: +0.0061 [-0.0123, +0.0383]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
