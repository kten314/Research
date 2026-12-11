# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.158 | 0.466 | 0.180 | 0.883 | 0.72 | 149/290 | 35.6 | gb35: logit@0.1 |
| prior | 0.272 | 0.738 | 0.299 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.241 | 0.674 | 0.313 | 0.875 | 0.84 | 283/290 | 85.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (gb35): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 73 | 0.05 | 0.01 |
| 0.1-0.2 | 24 | 0.15 | 0.04 |
| 0.2-0.3 | 21 | 0.24 | 0.00 |
| 0.3-0.4 | 23 | 0.35 | 0.09 |
| 0.4-0.5 | 21 | 0.45 | 0.14 |
| 0.5-0.6 | 29 | 0.55 | 0.31 |
| 0.6-0.7 | 32 | 0.66 | 0.31 |
| 0.7-0.8 | 27 | 0.75 | 0.44 |
| 0.8-0.9 | 23 | 0.84 | 0.74 |
| 0.9-1.0 | 17 | 0.94 | 0.88 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0433 [+0.0127, +0.0500] *
- lineament_between_candidate_and_nearest_well: -0.0127 [-0.0307, +0.0247]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0333 [+0.0267, +0.0373] *
- lineament_between_candidate_and_nearest_well: +0.0014 [-0.0062, +0.0081]

**gb35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0101 [-0.0213, +0.0137]
- lineament_between_candidate_and_nearest_well: -0.0141 [-0.0346, +0.0262]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
