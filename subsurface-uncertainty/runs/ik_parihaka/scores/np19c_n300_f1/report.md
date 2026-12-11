# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.194 | 0.639 | 0.136 | 0.647 | 0.43 | 54/290 | 40.6 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19c): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 153 | 0.04 | 0.19 |
| 0.1-0.2 | 46 | 0.15 | 0.22 |
| 0.2-0.3 | 26 | 0.25 | 0.19 |
| 0.3-0.4 | 11 | 0.35 | 0.27 |
| 0.4-0.5 | 13 | 0.46 | 0.31 |
| 0.5-0.6 | 12 | 0.54 | 0.50 |
| 0.6-0.7 | 14 | 0.64 | 0.36 |
| 0.7-0.8 | 11 | 0.74 | 0.45 |
| 0.8-0.9 | 2 | 0.87 | 0.50 |
| 0.9-1.0 | 2 | 0.92 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0206 [-0.0141, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0523 [-0.1291, +0.0199]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**np19c minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0002 [-0.0074, +0.0144]
- lineament_between_candidate_and_nearest_well: -0.0085 [-0.0251, +0.0175]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
