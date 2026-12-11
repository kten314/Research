# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.055 | 0.180 | 0.074 | 0.986 | 0.93 | 66/290 | 7.4 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (tta27s): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 172 | 0.02 | 0.00 |
| 0.1-0.2 | 26 | 0.14 | 0.08 |
| 0.2-0.3 | 13 | 0.26 | 0.15 |
| 0.3-0.4 | 13 | 0.35 | 0.38 |
| 0.4-0.5 | 17 | 0.46 | 0.82 |
| 0.5-0.6 | 8 | 0.53 | 0.88 |
| 0.6-0.7 | 13 | 0.64 | 0.92 |
| 0.7-0.8 | 4 | 0.74 | 1.00 |
| 0.8-0.9 | 5 | 0.84 | 1.00 |
| 0.9-1.0 | 19 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0324 [-0.0265, +0.0756]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0443, +0.0001]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**tta27s minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0165 [-0.0068, +0.0549]
- lineament_between_candidate_and_nearest_well: +0.0295 [-0.0200, +0.0594]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
