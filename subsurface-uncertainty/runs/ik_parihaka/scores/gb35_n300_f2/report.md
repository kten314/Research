# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.084 | 0.496 | 0.099 | 0.936 | 0.73 | 93/273 | 10.4 | gb35: logit@10 |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (gb35): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 157 | 0.01 | 0.00 |
| 0.1-0.2 | 7 | 0.15 | 0.00 |
| 0.2-0.3 | 12 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.35 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.25 |
| 0.5-0.6 | 2 | 0.56 | 0.50 |
| 0.6-0.7 | 3 | 0.65 | 0.67 |
| 0.7-0.8 | 5 | 0.76 | 0.40 |
| 0.8-0.9 | 6 | 0.86 | 1.00 |
| 0.9-1.0 | 73 | 0.99 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0647 [-0.0004, +0.1311]
- lineament_between_candidate_and_nearest_well: -0.0002 [-0.0165, +0.0268]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**gb35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0438 [-0.0075, +0.1073]
- lineament_between_candidate_and_nearest_well: +0.0365 [-0.0003, +0.0710]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
