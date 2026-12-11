# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.100 | 0.908 | 0.136 | 0.936 | 0.71 | 110/273 | 17.2 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (c26): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 140 | 0.01 | 0.00 |
| 0.1-0.2 | 10 | 0.14 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 6 | 0.36 | 0.00 |
| 0.4-0.5 | 8 | 0.44 | 0.12 |
| 0.5-0.6 | 15 | 0.53 | 0.00 |
| 0.6-0.7 | 10 | 0.66 | 0.60 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 13 | 0.86 | 1.00 |
| 0.9-1.0 | 59 | 0.98 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0830 [+0.0008, +0.1288] *
- lineament_between_candidate_and_nearest_well: +0.0003 [-0.0222, +0.0254]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**c26 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0622 [-0.0063, +0.1058]
- lineament_between_candidate_and_nearest_well: +0.0369 [-0.0020, +0.0696]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
