# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.031 | 0.153 | 0.070 | 0.978 | 0.91 | 67/266 | 3.6 | gb35: logit@1 |
| prior | 0.285 | 0.764 | 0.339 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.260 | 0.714 | 0.318 | 0.793 | 0.55 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (gb35): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 160 | 0.02 | 0.00 |
| 0.1-0.2 | 26 | 0.14 | 0.00 |
| 0.2-0.3 | 9 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.35 | 0.00 |
| 0.4-0.5 | 3 | 0.43 | 0.00 |
| 0.5-0.6 | 1 | 0.51 | 0.00 |
| 0.7-0.8 | 5 | 0.76 | 1.00 |
| 0.8-0.9 | 15 | 0.86 | 1.00 |
| 0.9-1.0 | 43 | 0.95 | 0.88 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0061 [-0.0026, +0.0182]
- lineament_between_candidate_and_nearest_well: +0.0044 [-0.0013, +0.0124]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0175 [-0.0026, +0.0284]
- lineament_between_candidate_and_nearest_well: -0.0022 [-0.0067, +0.0040]

**gb35 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0114 [-0.0260, +0.0166]
- lineament_between_candidate_and_nearest_well: +0.0066 [-0.0053, +0.0183]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
