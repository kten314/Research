# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.398 | 3.165 | 0.392 | 0.602 | 0.40 | 224/348 | 75.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapssl): Brier 0.0911, ECE 0.0877, reservoir fraction 0.056.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 59 | 0.02 | 0.12 |
| 0.1-0.2 | 28 | 0.15 | 0.25 |
| 0.2-0.3 | 14 | 0.25 | 0.21 |
| 0.3-0.4 | 23 | 0.35 | 0.17 |
| 0.4-0.5 | 11 | 0.44 | 0.18 |
| 0.5-0.6 | 18 | 0.52 | 0.33 |
| 0.6-0.7 | 22 | 0.66 | 0.23 |
| 0.7-0.8 | 17 | 0.75 | 0.24 |
| 0.8-0.9 | 33 | 0.86 | 0.33 |
| 0.9-1.0 | 123 | 0.98 | 0.32 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0282 [-0.0968, +0.0440]
- lineament_between_candidate_and_nearest_well: +0.0544 [+0.0289, +0.1007] *

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ik_mapssl minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0435 [-0.1092, +0.0467]
- lineament_between_candidate_and_nearest_well: +0.0756 [+0.0414, +0.0935] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
