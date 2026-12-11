# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.462 | 4.505 | 0.494 | 0.697 | 0.86 | 269/348 | 78.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.360 | 0.923 | 0.414 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.351 | 0.904 | 0.425 | 0.824 | 0.90 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (rk35): Brier 0.1073, ECE 0.1131, reservoir fraction 0.056.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 41 | 0.02 | 0.07 |
| 0.1-0.2 | 18 | 0.16 | 0.11 |
| 0.2-0.3 | 10 | 0.25 | 0.10 |
| 0.3-0.4 | 10 | 0.35 | 0.00 |
| 0.4-0.5 | 5 | 0.44 | 0.20 |
| 0.5-0.6 | 14 | 0.55 | 0.00 |
| 0.6-0.7 | 11 | 0.66 | 0.00 |
| 0.7-0.8 | 10 | 0.75 | 0.10 |
| 0.8-0.9 | 38 | 0.85 | 0.24 |
| 0.9-1.0 | 191 | 0.99 | 0.37 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0401 [-0.0613, +0.1340]
- lineament_between_candidate_and_nearest_well: +0.0901 [-0.0989, +0.0944]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0444 [+0.0110, +0.1047] *
- lineament_between_candidate_and_nearest_well: +0.0507 [-0.0078, +0.0552]

**rk35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0043 [-0.0810, +0.0797]
- lineament_between_candidate_and_nearest_well: +0.0393 [-0.0987, +0.0484]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
