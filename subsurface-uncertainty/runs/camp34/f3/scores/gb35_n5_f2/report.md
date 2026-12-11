# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.309 | 0.814 | 0.347 | 0.500 | 0.94 | 348/348 | 104.0 | gb35: hgb |
| prior | 0.309 | 0.814 | 0.347 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.308 | 0.811 | 0.349 | 0.929 | 0.93 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (gb35): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.5-0.6 | 348 | 0.60 | 0.25 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0630 [-0.0000, +0.0809]
- lineament_between_candidate_and_nearest_well: +0.0065 [-0.0071, +0.1025]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0661 [+0.0000, +0.0856] *
- lineament_between_candidate_and_nearest_well: +0.0074 [-0.0067, +0.1025]

**gb35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0031 [-0.0068, -0.0000] *
- lineament_between_candidate_and_nearest_well: -0.0009 [-0.0010, +0.0001]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
