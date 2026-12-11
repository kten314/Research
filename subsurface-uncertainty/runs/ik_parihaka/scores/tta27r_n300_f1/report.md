# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.052 | 0.164 | 0.067 | 0.993 | 0.97 | 55/290 | 10.0 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (tta27r): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 219 | 0.01 | 0.02 |
| 0.1-0.2 | 7 | 0.13 | 0.57 |
| 0.2-0.3 | 8 | 0.24 | 0.75 |
| 0.3-0.4 | 1 | 0.33 | 1.00 |
| 0.4-0.5 | 5 | 0.47 | 1.00 |
| 0.5-0.6 | 6 | 0.56 | 0.83 |
| 0.6-0.7 | 3 | 0.64 | 1.00 |
| 0.7-0.8 | 5 | 0.76 | 1.00 |
| 0.8-0.9 | 6 | 0.87 | 1.00 |
| 0.9-1.0 | 30 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0123 [-0.0127, +0.0408]
- lineament_between_candidate_and_nearest_well: -0.0503 [-0.1132, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**tta27r minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0085 [-0.0313, +0.0028]
- lineament_between_candidate_and_nearest_well: -0.0065 [-0.0668, +0.0085]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
