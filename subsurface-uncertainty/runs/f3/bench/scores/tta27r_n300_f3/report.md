# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.049 | 0.178 | 0.109 | 0.996 | 1.00 | 124/330 | 10.8 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (tta27r): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 128 | 0.05 | 0.00 |
| 0.1-0.2 | 47 | 0.14 | 0.00 |
| 0.2-0.3 | 22 | 0.25 | 0.00 |
| 0.3-0.4 | 9 | 0.35 | 0.00 |
| 0.4-0.5 | 9 | 0.44 | 0.11 |
| 0.5-0.6 | 4 | 0.53 | 0.00 |
| 0.6-0.7 | 6 | 0.64 | 0.33 |
| 0.7-0.8 | 6 | 0.73 | 0.17 |
| 0.8-0.9 | 6 | 0.83 | 0.50 |
| 0.9-1.0 | 93 | 0.99 | 0.97 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0197 [-0.0560, +0.0029]
- lineament_between_candidate_and_nearest_well: -0.0132 [-0.0378, +0.0154]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**tta27r minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0014 [-0.1261, +0.0978]
- lineament_between_candidate_and_nearest_well: -0.0278 [-0.0761, +0.0295]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
