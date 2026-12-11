# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.127 | 0.426 | 0.123 | 0.896 | 0.69 | 65/338 | 27.8 | gb35: logit@10 |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (gb35): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 220 | 0.02 | 0.04 |
| 0.1-0.2 | 29 | 0.15 | 0.28 |
| 0.2-0.3 | 14 | 0.25 | 0.57 |
| 0.3-0.4 | 10 | 0.35 | 0.90 |
| 0.4-0.5 | 11 | 0.44 | 0.91 |
| 0.5-0.6 | 11 | 0.55 | 0.82 |
| 0.6-0.7 | 3 | 0.65 | 1.00 |
| 0.7-0.8 | 6 | 0.76 | 0.83 |
| 0.8-0.9 | 9 | 0.87 | 0.22 |
| 0.9-1.0 | 25 | 0.96 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0481 [-0.0924, +0.0077]
- lineament_between_candidate_and_nearest_well: +0.0494 [+0.0055, +0.1024] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**gb35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0339 [-0.0810, +0.0201]
- lineament_between_candidate_and_nearest_well: +0.0341 [+0.0055, +0.0692] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
