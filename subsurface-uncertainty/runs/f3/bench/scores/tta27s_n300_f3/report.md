# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.073 | 0.240 | 0.132 | 0.994 | 1.00 | 133/330 | 15.4 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (tta27s): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 120 | 0.04 | 0.00 |
| 0.1-0.2 | 43 | 0.14 | 0.00 |
| 0.2-0.3 | 20 | 0.25 | 0.00 |
| 0.3-0.4 | 14 | 0.34 | 0.07 |
| 0.4-0.5 | 5 | 0.46 | 0.00 |
| 0.5-0.6 | 7 | 0.54 | 0.14 |
| 0.6-0.7 | 8 | 0.65 | 0.00 |
| 0.7-0.8 | 6 | 0.74 | 0.17 |
| 0.8-0.9 | 9 | 0.84 | 0.44 |
| 0.9-1.0 | 98 | 0.99 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0601, +0.0262]
- lineament_between_candidate_and_nearest_well: -0.0230 [-0.0598, +0.0154]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**tta27s minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0062 [-0.1267, +0.0985]
- lineament_between_candidate_and_nearest_well: -0.0376 [-0.0911, +0.0300]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
