# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.141 | 0.427 | 0.186 | 0.937 | 0.81 | 0/266 | 34.8 | gb35: logit@0.1 |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (gb35): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 53 | 0.08 | 0.00 |
| 0.1-0.2 | 150 | 0.14 | 0.06 |
| 0.2-0.3 | 53 | 0.24 | 0.75 |
| 0.3-0.4 | 10 | 0.33 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0198 [-0.1900, +0.0863]
- lineament_between_candidate_and_nearest_well: -0.0305 [-0.0753, +0.0020]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**gb35 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0193, +0.0466]
- lineament_between_candidate_and_nearest_well: +0.0134 [-0.0014, +0.0302]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
