# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.055 | 0.168 | 0.056 | 0.976 | 0.84 | 81/290 | 7.4 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (tta27k): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 187 | 0.01 | 0.00 |
| 0.1-0.2 | 12 | 0.17 | 0.17 |
| 0.2-0.3 | 5 | 0.25 | 0.00 |
| 0.3-0.4 | 5 | 0.34 | 0.20 |
| 0.4-0.5 | 7 | 0.44 | 0.71 |
| 0.5-0.6 | 19 | 0.52 | 0.84 |
| 0.6-0.7 | 4 | 0.66 | 0.75 |
| 0.7-0.8 | 5 | 0.75 | 0.40 |
| 0.8-0.9 | 22 | 0.86 | 0.77 |
| 0.9-1.0 | 24 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0207 [-0.0488, +0.0503]
- lineament_between_candidate_and_nearest_well: -0.0277 [-0.0679, +0.0124]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**tta27k minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0048 [-0.0224, +0.0234]
- lineament_between_candidate_and_nearest_well: +0.0384 [-0.0487, +0.0885]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
