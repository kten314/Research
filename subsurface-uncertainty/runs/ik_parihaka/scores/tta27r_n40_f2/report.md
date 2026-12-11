# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.091 | 0.308 | 0.128 | 0.947 | 0.71 | 105/273 | 15.2 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (tta27r): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 106 | 0.03 | 0.00 |
| 0.1-0.2 | 28 | 0.14 | 0.00 |
| 0.2-0.3 | 14 | 0.24 | 0.00 |
| 0.3-0.4 | 20 | 0.34 | 0.00 |
| 0.4-0.5 | 14 | 0.45 | 0.07 |
| 0.5-0.6 | 7 | 0.53 | 0.14 |
| 0.6-0.7 | 4 | 0.65 | 0.75 |
| 0.7-0.8 | 4 | 0.73 | 0.75 |
| 0.8-0.9 | 52 | 0.87 | 0.75 |
| 0.9-1.0 | 24 | 0.92 | 0.83 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0527 [+0.0000, +0.1125] *
- lineament_between_candidate_and_nearest_well: +0.0082 [-0.0050, +0.0209]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**tta27r minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0365 [-0.0031, +0.0895]
- lineament_between_candidate_and_nearest_well: +0.0148 [-0.0144, +0.0374]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
