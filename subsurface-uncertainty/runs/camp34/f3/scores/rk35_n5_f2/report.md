# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.436 | 4.923 | 0.510 | 0.753 | 0.94 | 316/348 | 91.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.309 | 0.814 | 0.347 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.308 | 0.811 | 0.349 | 0.929 | 0.93 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (rk35): Brier 0.0984, ECE 0.1097, reservoir fraction 0.056.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 21 | 0.00 | 0.00 |
| 0.1-0.2 | 2 | 0.16 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 8 | 0.34 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.00 |
| 0.5-0.6 | 99 | 0.51 | 0.04 |
| 0.6-0.7 | 1 | 0.69 | 0.00 |
| 0.7-0.8 | 4 | 0.75 | 0.00 |
| 0.8-0.9 | 6 | 0.81 | 0.17 |
| 0.9-1.0 | 202 | 1.00 | 0.41 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1976 [-0.1477, +0.4819]
- lineament_between_candidate_and_nearest_well: -0.0057 [-0.0515, +0.1691]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0661 [+0.0000, +0.0856] *
- lineament_between_candidate_and_nearest_well: +0.0074 [-0.0067, +0.1025]

**rk35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1315 [-0.1567, +0.4818]
- lineament_between_candidate_and_nearest_well: -0.0131 [-0.0530, +0.0701]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
