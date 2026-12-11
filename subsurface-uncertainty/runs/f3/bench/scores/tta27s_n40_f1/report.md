# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.174 | 0.485 | 0.195 | 0.888 | 0.73 | 181/334 | 42.6 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (tta27s): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 103 | 0.01 | 0.01 |
| 0.1-0.2 | 13 | 0.15 | 0.08 |
| 0.2-0.3 | 20 | 0.26 | 0.05 |
| 0.3-0.4 | 17 | 0.34 | 0.12 |
| 0.4-0.5 | 19 | 0.45 | 0.21 |
| 0.5-0.6 | 21 | 0.55 | 0.29 |
| 0.6-0.7 | 27 | 0.65 | 0.22 |
| 0.7-0.8 | 38 | 0.75 | 0.34 |
| 0.8-0.9 | 35 | 0.85 | 0.34 |
| 0.9-1.0 | 41 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0570 [-0.0330, +0.0870]
- lineament_between_candidate_and_nearest_well: +0.0179 [-0.0161, +0.0871]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**tta27s minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0493 [-0.0066, +0.0779]
- lineament_between_candidate_and_nearest_well: +0.0040 [-0.0286, +0.0320]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
