# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.364 | 3.995 | 0.348 | 0.635 | 0.28 | 163/334 | 59.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (rk35): Brier 0.0883, ECE 0.0862, reservoir fraction 0.058.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 146 | 0.00 | 0.10 |
| 0.1-0.2 | 15 | 0.15 | 0.73 |
| 0.2-0.3 | 4 | 0.25 | 0.25 |
| 0.3-0.4 | 6 | 0.33 | 0.50 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 8 | 0.52 | 0.50 |
| 0.6-0.7 | 10 | 0.67 | 0.60 |
| 0.7-0.8 | 5 | 0.75 | 0.40 |
| 0.8-0.9 | 12 | 0.86 | 0.42 |
| 0.9-1.0 | 126 | 0.99 | 0.32 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0604 [-0.0950, +0.1117]
- lineament_between_candidate_and_nearest_well: +0.0133 [-0.0035, +0.0727]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**rk35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0584 [-0.0673, +0.1112]
- lineament_between_candidate_and_nearest_well: +0.0154 [-0.0044, +0.0513]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
