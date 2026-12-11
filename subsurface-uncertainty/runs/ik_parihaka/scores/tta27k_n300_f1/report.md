# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.027 | 0.097 | 0.025 | 0.994 | 0.98 | 74/290 | 4.6 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (tta27k): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 212 | 0.01 | 0.01 |
| 0.2-0.3 | 1 | 0.26 | 0.00 |
| 0.3-0.4 | 3 | 0.39 | 0.33 |
| 0.4-0.5 | 3 | 0.45 | 0.67 |
| 0.5-0.6 | 8 | 0.56 | 0.62 |
| 0.6-0.7 | 3 | 0.66 | 0.33 |
| 0.7-0.8 | 5 | 0.73 | 1.00 |
| 0.8-0.9 | 16 | 0.85 | 0.94 |
| 0.9-1.0 | 39 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0004 [-0.0088, +0.0038]
- lineament_between_candidate_and_nearest_well: -0.0280 [-0.0398, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**tta27k minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0211 [-0.0741, +0.0107]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0442, +0.0658]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
