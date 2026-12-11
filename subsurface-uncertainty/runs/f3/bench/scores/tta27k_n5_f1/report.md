# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.154 | 0.447 | 0.101 | 0.836 | 0.60 | 146/334 | 42.6 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (tta27k): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 93 | 0.03 | 0.00 |
| 0.1-0.2 | 43 | 0.15 | 0.12 |
| 0.2-0.3 | 28 | 0.24 | 0.25 |
| 0.3-0.4 | 24 | 0.35 | 0.29 |
| 0.4-0.5 | 20 | 0.45 | 0.25 |
| 0.5-0.6 | 41 | 0.55 | 0.37 |
| 0.6-0.7 | 28 | 0.65 | 0.36 |
| 0.7-0.8 | 30 | 0.74 | 0.50 |
| 0.8-0.9 | 22 | 0.83 | 0.82 |
| 0.9-1.0 | 5 | 0.91 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0213 [-0.0599, +0.0536]
- lineament_between_candidate_and_nearest_well: -0.0125 [-0.0204, +0.0318]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**tta27k minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0193 [-0.0323, +0.0566]
- lineament_between_candidate_and_nearest_well: -0.0104 [-0.0214, +0.0175]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
