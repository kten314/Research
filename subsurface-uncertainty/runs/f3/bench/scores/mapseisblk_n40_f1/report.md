# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.240 | 1.696 | 0.202 | 0.821 | 0.73 | 126/334 | 44.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapseisblk): Brier 0.0548, ECE 0.0559, reservoir fraction 0.058.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 103 | 0.01 | 0.00 |
| 0.1-0.2 | 1 | 0.19 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.00 |
| 0.3-0.4 | 98 | 0.31 | 0.30 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 2 | 0.50 | 0.00 |
| 0.6-0.7 | 1 | 0.69 | 0.00 |
| 0.7-0.8 | 5 | 0.75 | 0.00 |
| 0.8-0.9 | 2 | 0.88 | 0.00 |
| 0.9-1.0 | 115 | 0.99 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1908 [+0.0535, +0.2518] *
- lineament_between_candidate_and_nearest_well: -0.0375 [-0.1074, +0.0810]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**ik_mapseisblk minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1831 [+0.0239, +0.3040] *
- lineament_between_candidate_and_nearest_well: -0.0514 [-0.1129, +0.0259]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
