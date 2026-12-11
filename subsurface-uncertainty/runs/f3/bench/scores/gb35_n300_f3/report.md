# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.041 | 0.130 | 0.040 | 0.991 | 0.98 | 113/330 | 8.4 | gb35: hgb |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (gb35): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 203 | 0.01 | 0.00 |
| 0.1-0.2 | 4 | 0.17 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.35 | 0.50 |
| 0.4-0.5 | 2 | 0.45 | 0.50 |
| 0.5-0.6 | 6 | 0.54 | 0.33 |
| 0.6-0.7 | 4 | 0.66 | 0.50 |
| 0.7-0.8 | 6 | 0.78 | 0.50 |
| 0.8-0.9 | 8 | 0.84 | 0.62 |
| 0.9-1.0 | 87 | 0.98 | 0.94 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0178 [-0.0701, -0.0000] *
- lineament_between_candidate_and_nearest_well: -0.0059 [-0.0166, +0.0188]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**gb35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.1183, +0.0942]
- lineament_between_candidate_and_nearest_well: -0.0205 [-0.0516, +0.0240]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
