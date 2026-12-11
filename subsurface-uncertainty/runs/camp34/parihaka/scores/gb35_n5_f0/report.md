# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.198 | 0.588 | 0.184 | 0.955 | 0.85 | 161/266 | 41.2 | gb35: logit@0.01 |
| prior | 0.204 | 0.599 | 0.182 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.204 | 0.600 | 0.247 | 0.309 | 0.32 | 20/266 | 25.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (gb35): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.3-0.4 | 105 | 0.39 | 0.00 |
| 0.4-0.5 | 161 | 0.41 | 0.36 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0513 [-0.0837, +0.0077]
- lineament_between_candidate_and_nearest_well: -0.0078 [-0.0115, +0.0390]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0599 [-0.0923, +0.0008]
- lineament_between_candidate_and_nearest_well: -0.0073 [-0.0113, +0.0402]

**gb35 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0086 [+0.0014, +0.0093] *
- lineament_between_candidate_and_nearest_well: -0.0005 [-0.0013, +0.0003]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
