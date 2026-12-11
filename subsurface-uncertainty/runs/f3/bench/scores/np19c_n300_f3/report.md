# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.283 | 0.905 | 0.254 | 0.576 | 0.24 | 55/330 | 67.2 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19c): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 170 | 0.03 | 0.27 |
| 0.1-0.2 | 51 | 0.14 | 0.45 |
| 0.2-0.3 | 35 | 0.24 | 0.29 |
| 0.3-0.4 | 19 | 0.35 | 0.26 |
| 0.4-0.5 | 10 | 0.47 | 0.10 |
| 0.5-0.6 | 15 | 0.55 | 0.47 |
| 0.6-0.7 | 7 | 0.66 | 0.14 |
| 0.7-0.8 | 7 | 0.75 | 0.29 |
| 0.8-0.9 | 9 | 0.84 | 0.11 |
| 0.9-1.0 | 7 | 0.95 | 0.14 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.1545, +0.0874]
- lineament_between_candidate_and_nearest_well: +0.0030 [-0.0504, +0.0682]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**np19c minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0019 [-0.0778, +0.0448]
- lineament_between_candidate_and_nearest_well: -0.0116 [-0.0522, +0.0250]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
