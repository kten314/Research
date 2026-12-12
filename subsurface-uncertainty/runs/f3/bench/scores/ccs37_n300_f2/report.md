# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.027 | 0.249 | 0.024 | 0.961 | 0.99 | 84/348 | 5.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs37): Brier 0.0192, ECE 0.0145, reservoir fraction 0.056.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 250 | 0.01 | 0.03 |
| 0.1-0.2 | 11 | 0.14 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.31 | 0.00 |
| 0.5-0.6 | 1 | 0.56 | 0.00 |
| 0.6-0.7 | 3 | 0.65 | 0.67 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 3 | 0.88 | 1.00 |
| 0.9-1.0 | 76 | 0.99 | 0.99 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0174 [-0.0320, -0.0001] *
- lineament_between_candidate_and_nearest_well: +0.0073 [-0.0230, +0.0385]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**ccs37 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0110 [-0.0993, +0.0334]
- lineament_between_candidate_and_nearest_well: +0.0074 [-0.0533, +0.0399]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
