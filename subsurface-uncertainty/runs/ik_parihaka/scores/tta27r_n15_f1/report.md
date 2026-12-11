# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.089 | 0.267 | 0.117 | 0.983 | 0.97 | 40/290 | 18.0 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (tta27r): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 207 | 0.03 | 0.02 |
| 0.1-0.2 | 22 | 0.15 | 0.45 |
| 0.2-0.3 | 12 | 0.25 | 0.58 |
| 0.3-0.4 | 9 | 0.35 | 1.00 |
| 0.4-0.5 | 8 | 0.46 | 1.00 |
| 0.5-0.6 | 15 | 0.54 | 1.00 |
| 0.6-0.7 | 6 | 0.64 | 1.00 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 6 | 0.86 | 1.00 |
| 0.9-1.0 | 1 | 0.91 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0309 [-0.0815, +0.0259]
- lineament_between_candidate_and_nearest_well: -0.0748 [-0.1399, +0.0112]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**tta27r minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0019 [-0.0928, +0.0426]
- lineament_between_candidate_and_nearest_well: +0.0184 [-0.0370, +0.0588]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
