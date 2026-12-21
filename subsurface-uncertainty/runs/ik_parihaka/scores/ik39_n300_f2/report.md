# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.067 | 0.256 | 0.040 | 0.956 | 0.82 | 85/273 | 10.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik39): Brier 0.0364, ECE 0.0354, reservoir fraction 0.035.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 164 | 0.01 | 0.00 |
| 0.1-0.2 | 8 | 0.16 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 14 | 0.34 | 0.21 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 7 | 0.56 | 0.57 |
| 0.6-0.7 | 13 | 0.65 | 0.62 |
| 0.7-0.8 | 13 | 0.75 | 0.85 |
| 0.8-0.9 | 37 | 0.84 | 0.84 |
| 0.9-1.0 | 14 | 0.96 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0398 [-0.0002, +0.0730]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0113, +0.0160]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**ik39 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0189 [-0.0073, +0.0527]
- lineament_between_candidate_and_nearest_well: +0.0349 [-0.0004, +0.0586]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
