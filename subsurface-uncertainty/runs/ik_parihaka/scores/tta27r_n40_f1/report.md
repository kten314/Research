# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.057 | 0.182 | 0.073 | 0.987 | 0.95 | 57/290 | 9.8 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (tta27r): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 178 | 0.02 | 0.00 |
| 0.1-0.2 | 28 | 0.15 | 0.14 |
| 0.2-0.3 | 11 | 0.24 | 0.18 |
| 0.3-0.4 | 16 | 0.35 | 0.56 |
| 0.4-0.5 | 12 | 0.46 | 0.83 |
| 0.5-0.6 | 7 | 0.57 | 1.00 |
| 0.6-0.7 | 8 | 0.64 | 1.00 |
| 0.7-0.8 | 9 | 0.73 | 1.00 |
| 0.8-0.9 | 3 | 0.84 | 1.00 |
| 0.9-1.0 | 18 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0342 [-0.0318, +0.0905]
- lineament_between_candidate_and_nearest_well: -0.0457 [-0.0669, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**tta27r minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0183 [-0.0073, +0.0621]
- lineament_between_candidate_and_nearest_well: +0.0204 [-0.0132, +0.0423]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
