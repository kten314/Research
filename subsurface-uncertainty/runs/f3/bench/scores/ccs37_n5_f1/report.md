# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.230 | 0.652 | 0.272 | 0.779 | 0.61 | 254/334 | 69.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs37): Brier 0.0601, ECE 0.0579, reservoir fraction 0.058.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 1 | 0.06 | 0.00 |
| 0.1-0.2 | 9 | 0.18 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.00 |
| 0.3-0.4 | 64 | 0.35 | 0.05 |
| 0.4-0.5 | 36 | 0.44 | 0.11 |
| 0.5-0.6 | 103 | 0.53 | 0.20 |
| 0.6-0.7 | 71 | 0.66 | 0.46 |
| 0.7-0.8 | 23 | 0.75 | 0.57 |
| 0.8-0.9 | 17 | 0.83 | 0.53 |
| 0.9-1.0 | 4 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0127 [-0.0135, +0.0458]
- lineament_between_candidate_and_nearest_well: +0.0070 [-0.0017, +0.0401]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**ccs37 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0107 [-0.0182, +0.0896]
- lineament_between_candidate_and_nearest_well: +0.0091 [-0.0045, +0.0209]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
