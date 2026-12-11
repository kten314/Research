# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.246 | 0.933 | 0.291 | 0.886 | 0.70 | 142/266 | 38.6 | gb35: logit@10 |
| prior | 0.436 | 1.101 | 0.515 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.431 | 1.090 | 0.511 | 0.440 | 0.13 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (gb35): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 73 | 0.03 | 0.00 |
| 0.1-0.2 | 18 | 0.14 | 0.11 |
| 0.2-0.3 | 21 | 0.24 | 0.05 |
| 0.3-0.4 | 12 | 0.34 | 0.17 |
| 0.4-0.5 | 14 | 0.47 | 0.07 |
| 0.5-0.6 | 7 | 0.56 | 0.00 |
| 0.6-0.7 | 9 | 0.64 | 0.00 |
| 0.7-0.8 | 14 | 0.75 | 0.21 |
| 0.8-0.9 | 12 | 0.86 | 0.17 |
| 0.9-1.0 | 86 | 0.98 | 0.55 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1445 [-0.0340, +0.2806]
- lineament_between_candidate_and_nearest_well: +0.0085 [-0.1931, +0.0320]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0785, +0.2195]
- lineament_between_candidate_and_nearest_well: +0.0841 [-0.0001, +0.0990]

**gb35 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1234 [-0.1025, +0.2379]
- lineament_between_candidate_and_nearest_well: -0.0756 [-0.1930, +0.0030]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
