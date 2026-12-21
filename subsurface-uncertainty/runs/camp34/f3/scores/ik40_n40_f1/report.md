# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.162 | 0.444 | 0.170 | 0.871 | 0.84 | 149/334 | 46.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.408 | 1.038 | 0.465 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.394 | 1.005 | 0.456 | 0.868 | 0.82 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik40): Brier 0.0386, ECE 0.0354, reservoir fraction 0.058.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 124 | 0.02 | 0.01 |
| 0.1-0.2 | 28 | 0.15 | 0.18 |
| 0.2-0.3 | 13 | 0.25 | 0.38 |
| 0.3-0.4 | 20 | 0.35 | 0.55 |
| 0.4-0.5 | 13 | 0.44 | 0.38 |
| 0.5-0.6 | 26 | 0.52 | 0.08 |
| 0.6-0.7 | 21 | 0.66 | 0.00 |
| 0.7-0.8 | 14 | 0.75 | 0.07 |
| 0.8-0.9 | 25 | 0.85 | 0.36 |
| 0.9-1.0 | 50 | 0.98 | 0.96 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1318 [+0.0475, +0.1608] *
- lineament_between_candidate_and_nearest_well: -0.0058 [-0.0095, +0.0428]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0342 [-0.0375, +0.1775]
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0170, +0.1160]

**ik40 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0975 [-0.0301, +0.1613]
- lineament_between_candidate_and_nearest_well: -0.0015 [-0.0774, +0.0183]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
