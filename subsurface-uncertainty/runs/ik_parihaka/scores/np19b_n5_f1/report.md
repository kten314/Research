# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.177 | 0.551 | 0.112 | 0.726 | 0.38 | 71/290 | 44.4 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19b): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 124 | 0.03 | 0.09 |
| 0.1-0.2 | 33 | 0.15 | 0.24 |
| 0.2-0.3 | 31 | 0.25 | 0.26 |
| 0.3-0.4 | 31 | 0.35 | 0.55 |
| 0.4-0.5 | 22 | 0.44 | 0.36 |
| 0.5-0.6 | 18 | 0.55 | 0.33 |
| 0.6-0.7 | 17 | 0.65 | 0.35 |
| 0.7-0.8 | 9 | 0.74 | 0.44 |
| 0.8-0.9 | 5 | 0.86 | 0.40 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0107 [-0.0613, +0.0493]
- lineament_between_candidate_and_nearest_well: -0.0115 [-0.0206, +0.0257]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**np19b minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0506 [+0.0065, +0.0787] *
- lineament_between_candidate_and_nearest_well: -0.0243 [-0.0298, -0.0069] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
