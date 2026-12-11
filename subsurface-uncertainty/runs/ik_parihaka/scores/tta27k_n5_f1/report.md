# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.072 | 0.278 | 0.174 | 0.992 | 0.98 | 77/290 | 6.8 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (tta27k): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 72 | 0.07 | 0.00 |
| 0.1-0.2 | 72 | 0.15 | 0.00 |
| 0.2-0.3 | 36 | 0.24 | 0.00 |
| 0.3-0.4 | 33 | 0.34 | 0.12 |
| 0.4-0.5 | 9 | 0.46 | 0.44 |
| 0.5-0.6 | 27 | 0.55 | 0.78 |
| 0.6-0.7 | 25 | 0.64 | 1.00 |
| 0.7-0.8 | 9 | 0.73 | 1.00 |
| 0.8-0.9 | 7 | 0.86 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0136 [+0.0001, +0.0328] *
- lineament_between_candidate_and_nearest_well: +0.0031 [-0.0026, +0.0100]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**tta27k minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0749 [+0.0097, +0.1332] *
- lineament_between_candidate_and_nearest_well: -0.0097 [-0.0271, -0.0004] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
