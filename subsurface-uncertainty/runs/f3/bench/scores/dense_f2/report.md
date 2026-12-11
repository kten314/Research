# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_dense | 0.030 | 0.341 | 0.033 | 0.954 | 0.99 | 83/348 | 6.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_dense): Brier 0.0191, ECE 0.0216, reservoir fraction 0.056.

Reliability (ik_dense):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 248 | 0.00 | 0.03 |
| 0.1-0.2 | 7 | 0.13 | 0.00 |
| 0.3-0.4 | 10 | 0.36 | 0.10 |
| 0.4-0.5 | 3 | 0.44 | 0.33 |
| 0.9-1.0 | 80 | 1.00 | 0.99 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_dense** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0060 [-0.0501, +0.0208]
- lineament_between_candidate_and_nearest_well: +0.0069 [-0.0048, +0.0327]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ik_dense minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0213 [-0.0495, +0.0215]
- lineament_between_candidate_and_nearest_well: +0.0281 [-0.0007, +0.0423]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
