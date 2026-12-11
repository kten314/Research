# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.490 | 1.260 | 0.555 | 0.549 | 0.19 | 290/290 | 88.0 | gb35: logit@0.01 |
| prior | 0.495 | 1.275 | 0.559 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.495 | 1.273 | 0.560 | 0.975 | 0.88 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (gb35): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.7-0.8 | 257 | 0.80 | 0.26 |
| 0.8-0.9 | 33 | 0.80 | 0.09 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2023 [+0.0058, +0.2183] *
- lineament_between_candidate_and_nearest_well: -0.0125 [-0.0155, +0.0069]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2054 [+0.0001, +0.2236] *
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0160, +0.0071]

**gb35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0031 [-0.0058, +0.0068]
- lineament_between_candidate_and_nearest_well: +0.0004 [-0.0003, +0.0006]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
