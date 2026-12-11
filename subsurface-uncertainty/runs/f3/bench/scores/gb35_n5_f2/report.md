# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | gb35: hgb |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (gb35): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.2-0.3 | 348 | 0.20 | 0.25 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1362 [-0.1847, +0.0370]
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0114, +0.0135]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**gb35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0163 [-0.0261, -0.0001] *
- lineament_between_candidate_and_nearest_well: -0.0055 [-0.0060, +0.0000]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
