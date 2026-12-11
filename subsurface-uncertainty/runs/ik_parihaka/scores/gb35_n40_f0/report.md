# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.069 | 0.306 | 0.061 | 0.963 | 0.85 | 77/266 | 10.6 | gb35: logit@10 |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (gb35): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 173 | 0.00 | 0.01 |
| 0.1-0.2 | 7 | 0.14 | 0.00 |
| 0.2-0.3 | 5 | 0.23 | 0.20 |
| 0.3-0.4 | 4 | 0.34 | 0.25 |
| 0.4-0.5 | 3 | 0.45 | 0.33 |
| 0.5-0.6 | 4 | 0.56 | 0.75 |
| 0.6-0.7 | 6 | 0.65 | 0.17 |
| 0.7-0.8 | 6 | 0.76 | 0.50 |
| 0.8-0.9 | 9 | 0.87 | 0.56 |
| 0.9-1.0 | 49 | 0.98 | 0.86 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0194 [-0.0040, +0.0861]
- lineament_between_candidate_and_nearest_well: -0.0145 [-0.0191, +0.0085]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**gb35 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0287 [-0.0098, +0.1225]
- lineament_between_candidate_and_nearest_well: +0.0092 [-0.0088, +0.0198]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
