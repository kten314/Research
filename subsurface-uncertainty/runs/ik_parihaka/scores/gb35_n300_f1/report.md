# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.060 | 0.201 | 0.059 | 0.970 | 0.91 | 59/290 | 11.6 | gb35: logit@10 |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (gb35): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 180 | 0.02 | 0.02 |
| 0.1-0.2 | 25 | 0.14 | 0.12 |
| 0.2-0.3 | 11 | 0.25 | 0.00 |
| 0.3-0.4 | 15 | 0.34 | 0.60 |
| 0.4-0.5 | 10 | 0.46 | 0.70 |
| 0.5-0.6 | 8 | 0.56 | 0.88 |
| 0.6-0.7 | 2 | 0.65 | 1.00 |
| 0.7-0.8 | 8 | 0.74 | 0.88 |
| 0.8-0.9 | 14 | 0.86 | 1.00 |
| 0.9-1.0 | 17 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0091 [-0.0292, +0.0389]
- lineament_between_candidate_and_nearest_well: -0.0408 [-0.0698, +0.0011]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**gb35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0116 [-0.0291, -0.0016] *
- lineament_between_candidate_and_nearest_well: +0.0030 [-0.0462, +0.0354]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
