# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.167 | 1.243 | 0.197 | 0.879 | 0.63 | 134/334 | 27.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapmlv): Brier 0.0550, ECE 0.0498, reservoir fraction 0.058.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 34 | 0.06 | 0.00 |
| 0.1-0.2 | 70 | 0.15 | 0.00 |
| 0.2-0.3 | 20 | 0.25 | 0.00 |
| 0.3-0.4 | 76 | 0.33 | 0.12 |
| 0.4-0.5 | 10 | 0.44 | 0.50 |
| 0.5-0.6 | 14 | 0.52 | 0.43 |
| 0.6-0.7 | 26 | 0.65 | 0.54 |
| 0.7-0.8 | 12 | 0.75 | 0.58 |
| 0.8-0.9 | 10 | 0.83 | 0.90 |
| 0.9-1.0 | 62 | 0.99 | 0.60 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0592 [+0.0109, +0.0805] *
- lineament_between_candidate_and_nearest_well: +0.0096 [-0.0120, +0.0624]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**ik_mapmlv minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0515 [+0.0233, +0.0805] *
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0253, +0.0122]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
