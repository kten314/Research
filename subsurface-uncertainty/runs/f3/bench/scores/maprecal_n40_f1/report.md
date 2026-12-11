# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.151 | 0.442 | 0.124 | 0.848 | 0.70 | 101/334 | 34.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_maprecal): Brier 0.0411, ECE 0.0417, reservoir fraction 0.058.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 88 | 0.01 | 0.00 |
| 0.1-0.2 | 3 | 0.15 | 0.00 |
| 0.2-0.3 | 11 | 0.25 | 0.00 |
| 0.3-0.4 | 131 | 0.31 | 0.22 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 4 | 0.53 | 0.00 |
| 0.6-0.7 | 10 | 0.68 | 0.50 |
| 0.7-0.8 | 21 | 0.75 | 0.48 |
| 0.8-0.9 | 33 | 0.86 | 0.42 |
| 0.9-1.0 | 30 | 0.98 | 0.97 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0927 [+0.0398, +0.1255] *
- lineament_between_candidate_and_nearest_well: -0.0119 [-0.0486, +0.0556]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**ik_maprecal minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0851 [+0.0282, +0.1524] *
- lineament_between_candidate_and_nearest_well: -0.0257 [-0.0570, +0.0038]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
