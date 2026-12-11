# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.230 | 0.652 | 0.270 | 0.764 | 0.62 | 229/273 | 65.8 | gb35: logit@0.1 |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (gb35): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 4 | 0.15 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 33 | 0.36 | 0.03 |
| 0.4-0.5 | 82 | 0.46 | 0.17 |
| 0.5-0.6 | 81 | 0.54 | 0.19 |
| 0.6-0.7 | 42 | 0.64 | 0.55 |
| 0.7-0.8 | 20 | 0.74 | 0.55 |
| 0.8-0.9 | 4 | 0.81 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0064 [-0.0102, +0.0373]
- lineament_between_candidate_and_nearest_well: -0.0207 [-0.0344, +0.0075]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**gb35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0109 [-0.0114, +0.0467]
- lineament_between_candidate_and_nearest_well: -0.0225 [-0.0367, +0.0011]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
