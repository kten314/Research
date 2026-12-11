# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.281 | 0.788 | 0.237 | 0.597 | 0.39 | 158/330 | 70.4 | gb35: logit@1 |
| prior | 0.237 | 0.668 | 0.173 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.173 | 0.818 | 0.56 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (gb35): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 74 | 0.04 | 0.08 |
| 0.1-0.2 | 32 | 0.15 | 0.44 |
| 0.2-0.3 | 32 | 0.25 | 0.41 |
| 0.3-0.4 | 34 | 0.35 | 0.38 |
| 0.4-0.5 | 24 | 0.46 | 0.38 |
| 0.5-0.6 | 28 | 0.56 | 0.32 |
| 0.6-0.7 | 28 | 0.65 | 0.21 |
| 0.7-0.8 | 26 | 0.76 | 0.27 |
| 0.8-0.9 | 32 | 0.85 | 0.31 |
| 0.9-1.0 | 20 | 0.94 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0020 [-0.1638, +0.0446]
- lineament_between_candidate_and_nearest_well: +0.0198 [-0.0178, +0.0511]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0300, +0.0181]
- lineament_between_candidate_and_nearest_well: +0.0041 [+0.0013, +0.0350] *

**gb35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0004 [-0.1387, +0.0446]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0198, +0.0351]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
