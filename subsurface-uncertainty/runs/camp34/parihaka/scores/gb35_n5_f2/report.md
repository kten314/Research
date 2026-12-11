# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.170 | 0.528 | 0.260 | 0.917 | 0.76 | 150/273 | 34.2 | gb35: logit@0.1 |
| prior | 0.209 | 0.610 | 0.155 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.315 | 0.931 | 0.71 | 76/273 | 17.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (gb35): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 1 | 0.19 | 0.00 |
| 0.2-0.3 | 26 | 0.26 | 0.00 |
| 0.3-0.4 | 96 | 0.35 | 0.01 |
| 0.4-0.5 | 61 | 0.44 | 0.10 |
| 0.5-0.6 | 55 | 0.55 | 0.65 |
| 0.6-0.7 | 32 | 0.64 | 0.75 |
| 0.7-0.8 | 2 | 0.73 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0135 [-0.0141, +0.0333]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0166, +0.0125]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0006 [-0.0403, +0.0270]
- lineament_between_candidate_and_nearest_well: +0.0049 [-0.0076, +0.0136]

**gb35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0141 [-0.0079, +0.0313]
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0090, +0.0069]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
