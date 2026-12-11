# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.026 | 0.161 | 0.019 | 0.978 | 0.99 | 85/348 | 5.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (cck35): Brier 0.0194, ECE 0.0144, reservoir fraction 0.056.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 233 | 0.02 | 0.02 |
| 0.1-0.2 | 26 | 0.14 | 0.12 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.34 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 1 | 0.56 | 0.00 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 6 | 0.85 | 1.00 |
| 0.9-1.0 | 73 | 1.00 | 0.99 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0121 [-0.0291, +0.0048]
- lineament_between_candidate_and_nearest_well: +0.0056 [-0.0228, +0.0344]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**cck35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0057 [-0.0950, +0.0400]
- lineament_between_candidate_and_nearest_well: +0.0057 [-0.0539, +0.0386]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
