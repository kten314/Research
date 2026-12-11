# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.214 | 0.694 | 0.197 | 0.791 | 0.55 | 150/334 | 47.2 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (c26): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 101 | 0.03 | 0.00 |
| 0.1-0.2 | 46 | 0.14 | 0.28 |
| 0.2-0.3 | 18 | 0.25 | 0.22 |
| 0.3-0.4 | 19 | 0.34 | 0.26 |
| 0.4-0.5 | 6 | 0.44 | 0.00 |
| 0.5-0.6 | 15 | 0.53 | 0.33 |
| 0.6-0.7 | 24 | 0.66 | 0.42 |
| 0.7-0.8 | 18 | 0.75 | 0.33 |
| 0.8-0.9 | 35 | 0.84 | 0.43 |
| 0.9-1.0 | 52 | 0.95 | 0.56 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0468 [-0.0617, +0.0777]
- lineament_between_candidate_and_nearest_well: -0.0052 [-0.0177, +0.0439]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**c26 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0449 [-0.0274, +0.0692]
- lineament_between_candidate_and_nearest_well: -0.0032 [-0.0186, +0.0290]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
