# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.417 | 5.191 | 0.429 | 0.720 | 0.46 | 227/334 | 61.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapssl): Brier 0.0897, ECE 0.0916, reservoir fraction 0.058.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 103 | 0.00 | 0.04 |
| 0.1-0.2 | 1 | 0.12 | 1.00 |
| 0.3-0.4 | 3 | 0.35 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 4 | 0.56 | 0.00 |
| 0.6-0.7 | 5 | 0.62 | 0.00 |
| 0.7-0.8 | 8 | 0.75 | 0.25 |
| 0.8-0.9 | 4 | 0.83 | 0.00 |
| 0.9-1.0 | 204 | 1.00 | 0.39 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2139 [+0.1228, +0.2544] *
- lineament_between_candidate_and_nearest_well: -0.0013 [-0.0467, +0.1796]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**ik_mapssl minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2063 [+0.0958, +0.2908] *
- lineament_between_candidate_and_nearest_well: -0.0152 [-0.0593, +0.1245]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
