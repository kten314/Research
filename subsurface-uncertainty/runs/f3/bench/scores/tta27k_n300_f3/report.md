# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.123 | 0.335 | 0.214 | 0.995 | 1.00 | 205/330 | 43.2 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (tta27k): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 85 | 0.01 | 0.00 |
| 0.1-0.2 | 17 | 0.15 | 0.00 |
| 0.2-0.3 | 11 | 0.25 | 0.00 |
| 0.3-0.4 | 12 | 0.33 | 0.00 |
| 0.4-0.5 | 11 | 0.44 | 0.00 |
| 0.5-0.6 | 33 | 0.53 | 0.00 |
| 0.6-0.7 | 62 | 0.63 | 0.05 |
| 0.7-0.8 | 8 | 0.75 | 0.50 |
| 0.8-0.9 | 2 | 0.84 | 0.50 |
| 0.9-1.0 | 89 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0809 [-0.0060, +0.1189]
- lineament_between_candidate_and_nearest_well: -0.0241 [-0.0657, +0.0061]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**tta27k minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1020 [-0.1219, +0.1999]
- lineament_between_candidate_and_nearest_well: -0.0387 [-0.0903, +0.0263]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
