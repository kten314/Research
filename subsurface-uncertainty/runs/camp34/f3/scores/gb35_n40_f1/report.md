# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.180 | 0.680 | 0.141 | 0.821 | 0.60 | 125/334 | 39.2 | gb35: logit@10 |
| prior | 0.408 | 1.038 | 0.465 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.394 | 1.005 | 0.456 | 0.868 | 0.82 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (gb35): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 162 | 0.02 | 0.07 |
| 0.1-0.2 | 21 | 0.15 | 0.24 |
| 0.2-0.3 | 12 | 0.26 | 0.33 |
| 0.3-0.4 | 14 | 0.33 | 0.29 |
| 0.4-0.5 | 13 | 0.44 | 0.23 |
| 0.5-0.6 | 17 | 0.54 | 0.47 |
| 0.6-0.7 | 16 | 0.65 | 0.25 |
| 0.7-0.8 | 12 | 0.76 | 0.67 |
| 0.8-0.9 | 14 | 0.87 | 0.43 |
| 0.9-1.0 | 53 | 0.98 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0617 [-0.0435, +0.0938]
- lineament_between_candidate_and_nearest_well: +0.0084 [-0.0379, +0.0767]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0342 [-0.0375, +0.1775]
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0170, +0.1160]

**gb35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0274 [-0.1356, +0.1103]
- lineament_between_candidate_and_nearest_well: +0.0127 [-0.0792, +0.0355]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
