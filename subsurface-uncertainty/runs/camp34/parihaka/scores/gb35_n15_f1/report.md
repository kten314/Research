# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.250 | 0.707 | 0.203 | 0.612 | 0.24 | 140/290 | 53.0 | gb35: logit@1 |
| prior | 0.268 | 0.730 | 0.292 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.269 | 0.730 | 0.319 | 0.378 | 0.07 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (gb35): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 62 | 0.04 | 0.08 |
| 0.1-0.2 | 37 | 0.15 | 0.27 |
| 0.2-0.3 | 26 | 0.25 | 0.19 |
| 0.3-0.4 | 25 | 0.35 | 0.20 |
| 0.4-0.5 | 28 | 0.45 | 0.36 |
| 0.5-0.6 | 24 | 0.55 | 0.50 |
| 0.6-0.7 | 30 | 0.65 | 0.30 |
| 0.7-0.8 | 31 | 0.75 | 0.29 |
| 0.8-0.9 | 20 | 0.85 | 0.10 |
| 0.9-1.0 | 7 | 0.92 | 0.43 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0131 [-0.0793, +0.1739]
- lineament_between_candidate_and_nearest_well: -0.0245 [-0.0875, +0.0587]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0138, +0.0057]
- lineament_between_candidate_and_nearest_well: +0.0071 [-0.0007, +0.0126]

**gb35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0791, +0.1696]
- lineament_between_candidate_and_nearest_well: -0.0316 [-0.0932, +0.0588]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
