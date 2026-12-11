# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.091 | 0.316 | 0.180 | 0.980 | 0.95 | 63/290 | 8.2 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (tta27s): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 76 | 0.07 | 0.00 |
| 0.1-0.2 | 68 | 0.14 | 0.00 |
| 0.2-0.3 | 55 | 0.24 | 0.07 |
| 0.3-0.4 | 28 | 0.36 | 0.25 |
| 0.4-0.5 | 28 | 0.45 | 0.89 |
| 0.5-0.6 | 25 | 0.54 | 0.96 |
| 0.6-0.7 | 4 | 0.67 | 1.00 |
| 0.7-0.8 | 4 | 0.77 | 1.00 |
| 0.8-0.9 | 2 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0028 [-0.0242, +0.0440]
- lineament_between_candidate_and_nearest_well: +0.0041 [-0.0020, +0.0150]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**tta27s minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0642 [+0.0120, +0.1108] *
- lineament_between_candidate_and_nearest_well: -0.0086 [-0.0195, -0.0009] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
