# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.076 | 0.478 | 0.078 | 0.952 | 0.75 | 91/273 | 11.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs39): Brier 0.0391, ECE 0.0387, reservoir fraction 0.035.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 166 | 0.00 | 0.00 |
| 0.1-0.2 | 3 | 0.17 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 9 | 0.33 | 0.22 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 3 | 0.52 | 0.00 |
| 0.6-0.7 | 8 | 0.66 | 0.62 |
| 0.7-0.8 | 4 | 0.75 | 0.50 |
| 0.8-0.9 | 18 | 0.86 | 0.94 |
| 0.9-1.0 | 55 | 0.97 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0559 [-0.0001, +0.1041]
- lineament_between_candidate_and_nearest_well: +0.0023 [-0.0120, +0.0242]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**ccs39 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0350 [-0.0072, +0.0813]
- lineament_between_candidate_and_nearest_well: +0.0389 [-0.0001, +0.0684]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
