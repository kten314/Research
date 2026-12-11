# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.176 | 1.272 | 0.218 | 0.871 | 0.64 | 140/334 | 31.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapmlv): Brier 0.0582, ECE 0.0532, reservoir fraction 0.058.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 14 | 0.06 | 0.00 |
| 0.1-0.2 | 60 | 0.17 | 0.00 |
| 0.2-0.3 | 50 | 0.25 | 0.00 |
| 0.3-0.4 | 70 | 0.35 | 0.14 |
| 0.4-0.5 | 17 | 0.44 | 0.24 |
| 0.5-0.6 | 21 | 0.53 | 0.62 |
| 0.6-0.7 | 23 | 0.65 | 0.39 |
| 0.7-0.8 | 11 | 0.75 | 0.73 |
| 0.8-0.9 | 11 | 0.84 | 0.82 |
| 0.9-1.0 | 57 | 1.00 | 0.60 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0283 [-0.0372, +0.0397]
- lineament_between_candidate_and_nearest_well: +0.0056 [-0.0022, +0.0325]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**ik_mapmlv minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0263 [-0.0113, +0.0590]
- lineament_between_candidate_and_nearest_well: +0.0077 [-0.0031, +0.0133]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
