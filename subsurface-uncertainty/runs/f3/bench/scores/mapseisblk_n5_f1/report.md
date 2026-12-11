# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.361 | 2.686 | 0.334 | 0.601 | 0.19 | 203/334 | 63.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapseisblk): Brier 0.0859, ECE 0.0811, reservoir fraction 0.058.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 90 | 0.01 | 0.03 |
| 0.1-0.2 | 17 | 0.17 | 0.41 |
| 0.2-0.3 | 4 | 0.25 | 0.50 |
| 0.3-0.4 | 20 | 0.34 | 0.25 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 14 | 0.53 | 0.36 |
| 0.6-0.7 | 24 | 0.66 | 0.50 |
| 0.7-0.8 | 16 | 0.75 | 0.50 |
| 0.8-0.9 | 49 | 0.85 | 0.47 |
| 0.9-1.0 | 97 | 0.97 | 0.23 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0774 [-0.0216, +0.1102]
- lineament_between_candidate_and_nearest_well: -0.0007 [-0.0241, +0.0749]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**ik_mapseisblk minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0755 [+0.0062, +0.1356] *
- lineament_between_candidate_and_nearest_well: +0.0014 [-0.0251, +0.0493]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
