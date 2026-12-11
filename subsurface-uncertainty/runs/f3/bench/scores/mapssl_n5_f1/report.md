# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.383 | 3.536 | 0.369 | 0.633 | 0.34 | 203/334 | 63.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapssl): Brier 0.0908, ECE 0.0879, reservoir fraction 0.058.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 92 | 0.02 | 0.07 |
| 0.1-0.2 | 19 | 0.16 | 0.37 |
| 0.2-0.3 | 5 | 0.25 | 0.00 |
| 0.3-0.4 | 15 | 0.34 | 0.27 |
| 0.4-0.5 | 3 | 0.44 | 0.67 |
| 0.5-0.6 | 9 | 0.53 | 0.33 |
| 0.6-0.7 | 24 | 0.65 | 0.42 |
| 0.7-0.8 | 5 | 0.75 | 0.20 |
| 0.8-0.9 | 34 | 0.86 | 0.44 |
| 0.9-1.0 | 128 | 0.99 | 0.30 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1041 [-0.0095, +0.1815]
- lineament_between_candidate_and_nearest_well: +0.0037 [-0.0283, +0.0843]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**ik_mapssl minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1021 [+0.0158, +0.2245] *
- lineament_between_candidate_and_nearest_well: +0.0058 [-0.0292, +0.0576]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
