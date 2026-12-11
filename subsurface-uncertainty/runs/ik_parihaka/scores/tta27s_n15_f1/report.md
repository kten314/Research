# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.084 | 0.263 | 0.092 | 0.974 | 0.93 | 41/290 | 17.4 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (tta27s): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 204 | 0.03 | 0.03 |
| 0.1-0.2 | 21 | 0.14 | 0.38 |
| 0.2-0.3 | 17 | 0.24 | 0.47 |
| 0.3-0.4 | 7 | 0.36 | 1.00 |
| 0.4-0.5 | 6 | 0.48 | 1.00 |
| 0.5-0.6 | 8 | 0.55 | 1.00 |
| 0.6-0.7 | 8 | 0.66 | 1.00 |
| 0.7-0.8 | 7 | 0.74 | 1.00 |
| 0.8-0.9 | 8 | 0.84 | 1.00 |
| 0.9-1.0 | 4 | 0.91 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0461 [-0.1162, +0.0240]
- lineament_between_candidate_and_nearest_well: -0.0782 [-0.1439, +0.0115]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**tta27s minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0171 [-0.1299, +0.0227]
- lineament_between_candidate_and_nearest_well: +0.0151 [-0.0403, +0.0548]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
