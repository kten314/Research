# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.159 | 0.510 | 0.126 | 0.847 | 0.56 | 104/273 | 28.8 | gb35: logit@1 |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (gb35): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 79 | 0.05 | 0.00 |
| 0.1-0.2 | 47 | 0.14 | 0.02 |
| 0.2-0.3 | 29 | 0.24 | 0.28 |
| 0.3-0.4 | 14 | 0.36 | 0.36 |
| 0.4-0.5 | 10 | 0.44 | 0.40 |
| 0.5-0.6 | 16 | 0.55 | 0.38 |
| 0.6-0.7 | 21 | 0.66 | 0.52 |
| 0.7-0.8 | 15 | 0.74 | 0.53 |
| 0.8-0.9 | 20 | 0.85 | 0.65 |
| 0.9-1.0 | 22 | 0.96 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0536 [-0.0689, +0.1346]
- lineament_between_candidate_and_nearest_well: -0.0499 [-0.0774, +0.0330]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**gb35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0185 [-0.0524, +0.0955]
- lineament_between_candidate_and_nearest_well: -0.0288 [-0.0418, +0.0429]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
