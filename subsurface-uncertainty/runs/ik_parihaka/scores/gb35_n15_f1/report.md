# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.173 | 0.520 | 0.131 | 0.768 | 0.50 | 43/290 | 38.2 | gb35: logit@1 |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (gb35): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 144 | 0.03 | 0.08 |
| 0.1-0.2 | 64 | 0.14 | 0.31 |
| 0.2-0.3 | 29 | 0.24 | 0.45 |
| 0.3-0.4 | 10 | 0.34 | 0.50 |
| 0.4-0.5 | 15 | 0.45 | 0.73 |
| 0.5-0.6 | 9 | 0.55 | 0.33 |
| 0.6-0.7 | 11 | 0.65 | 0.36 |
| 0.7-0.8 | 5 | 0.72 | 0.20 |
| 0.8-0.9 | 2 | 0.83 | 1.00 |
| 0.9-1.0 | 1 | 0.90 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0154 [-0.0881, +0.0414]
- lineament_between_candidate_and_nearest_well: -0.0872 [-0.1794, +0.0326]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**gb35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0135 [-0.0438, +0.0377]
- lineament_between_candidate_and_nearest_well: +0.0060 [-0.0368, +0.0322]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
