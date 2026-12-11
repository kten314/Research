# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.146 | 0.442 | 0.052 | 0.831 | 0.67 | 63/302 | 32.4 | gb35: logit@0.1 |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (gb35): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 117 | 0.04 | 0.07 |
| 0.1-0.2 | 60 | 0.15 | 0.18 |
| 0.2-0.3 | 39 | 0.25 | 0.31 |
| 0.3-0.4 | 23 | 0.36 | 0.39 |
| 0.4-0.5 | 18 | 0.45 | 0.50 |
| 0.5-0.6 | 25 | 0.54 | 0.72 |
| 0.6-0.7 | 14 | 0.65 | 0.71 |
| 0.7-0.8 | 5 | 0.75 | 0.80 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0093 [-0.0098, +0.1016]
- lineament_between_candidate_and_nearest_well: -0.0339 [-0.1037, +0.0016]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**gb35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0071 [-0.0081, +0.0360]
- lineament_between_candidate_and_nearest_well: +0.0077 [-0.0226, +0.0317]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
