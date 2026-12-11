# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.169 | 0.502 | 0.122 | 0.799 | 0.52 | 113/334 | 41.4 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (tta27s): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 162 | 0.03 | 0.07 |
| 0.1-0.2 | 32 | 0.15 | 0.34 |
| 0.2-0.3 | 16 | 0.24 | 0.44 |
| 0.3-0.4 | 11 | 0.35 | 0.09 |
| 0.4-0.5 | 14 | 0.45 | 0.21 |
| 0.5-0.6 | 17 | 0.55 | 0.59 |
| 0.6-0.7 | 33 | 0.66 | 0.42 |
| 0.7-0.8 | 37 | 0.74 | 0.59 |
| 0.8-0.9 | 10 | 0.85 | 0.50 |
| 0.9-1.0 | 2 | 0.92 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0186 [-0.0864, +0.0756]
- lineament_between_candidate_and_nearest_well: -0.0190 [-0.0235, +0.0280]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**tta27s minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0166 [-0.0595, +0.0667]
- lineament_between_candidate_and_nearest_well: -0.0169 [-0.0202, +0.0176]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
