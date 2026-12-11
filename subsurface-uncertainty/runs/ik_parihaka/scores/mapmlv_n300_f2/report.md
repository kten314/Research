# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.115 | 0.602 | 0.086 | 0.873 | 0.73 | 87/273 | 19.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapmlv): Brier 0.0441, ECE 0.0473, reservoir fraction 0.035.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 143 | 0.03 | 0.04 |
| 0.1-0.2 | 38 | 0.14 | 0.05 |
| 0.3-0.4 | 5 | 0.35 | 0.60 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 3 | 0.54 | 0.67 |
| 0.6-0.7 | 16 | 0.66 | 0.44 |
| 0.7-0.8 | 8 | 0.75 | 0.38 |
| 0.8-0.9 | 26 | 0.86 | 0.73 |
| 0.9-1.0 | 33 | 0.96 | 0.76 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0590 [+0.0031, +0.0679] *
- lineament_between_candidate_and_nearest_well: -0.0143 [-0.0394, +0.0086]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**ik_mapmlv minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0381 [-0.0041, +0.0626]
- lineament_between_candidate_and_nearest_well: +0.0224 [-0.0014, +0.0295]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
