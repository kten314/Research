# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.164 | 0.537 | 0.131 | 0.831 | 0.67 | 46/302 | 34.6 | gb35: logit@1 |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (gb35): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 197 | 0.03 | 0.11 |
| 0.1-0.2 | 33 | 0.14 | 0.39 |
| 0.2-0.3 | 17 | 0.25 | 0.59 |
| 0.3-0.4 | 9 | 0.35 | 0.44 |
| 0.4-0.5 | 9 | 0.46 | 0.78 |
| 0.5-0.6 | 11 | 0.55 | 0.64 |
| 0.6-0.7 | 11 | 0.65 | 0.82 |
| 0.7-0.8 | 7 | 0.77 | 0.71 |
| 0.8-0.9 | 8 | 0.84 | 0.62 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0098 [-0.1002, +0.0712]
- lineament_between_candidate_and_nearest_well: -0.0251 [-0.0728, +0.0010]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**gb35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0051 [-0.0476, +0.0432]
- lineament_between_candidate_and_nearest_well: +0.0274 [-0.0125, +0.0391]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
