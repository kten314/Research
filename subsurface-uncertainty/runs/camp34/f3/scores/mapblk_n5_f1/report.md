# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.363 | 2.623 | 0.374 | 0.676 | 0.73 | 174/334 | 62.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.308 | 0.811 | 0.340 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.306 | 0.807 | 0.338 | 0.844 | 0.85 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapblk): Brier 0.0813, ECE 0.0819, reservoir fraction 0.058.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 157 | 0.32 | 0.18 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 10 | 0.51 | 0.00 |
| 0.6-0.7 | 4 | 0.66 | 0.25 |
| 0.7-0.8 | 4 | 0.75 | 0.00 |
| 0.8-0.9 | 8 | 0.82 | 0.00 |
| 0.9-1.0 | 145 | 0.98 | 0.40 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1396 [-0.1752, +0.3014]
- lineament_between_candidate_and_nearest_well: -0.0027 [-0.0176, +0.0432]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0225 [-0.0122, +0.0807]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0100, +0.0236]

**ik_mapblk minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1172 [-0.1969, +0.2793]
- lineament_between_candidate_and_nearest_well: +0.0035 [-0.0114, +0.0196]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
