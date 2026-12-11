# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.343 | 3.373 | 0.351 | 0.746 | 0.47 | 165/338 | 55.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (rk35): Brier 0.0558, ECE 0.0572, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 139 | 0.00 | 0.07 |
| 0.1-0.2 | 32 | 0.14 | 0.34 |
| 0.3-0.4 | 2 | 0.38 | 0.00 |
| 0.6-0.7 | 2 | 0.62 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 39 | 0.87 | 0.08 |
| 0.9-1.0 | 123 | 1.00 | 0.44 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1512 [+0.0046, +0.3745] *
- lineament_between_candidate_and_nearest_well: -0.0181 [-0.1082, +0.0026]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**rk35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1588 [+0.0182, +0.4531] *
- lineament_between_candidate_and_nearest_well: -0.0330 [-0.1187, -0.0066] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
