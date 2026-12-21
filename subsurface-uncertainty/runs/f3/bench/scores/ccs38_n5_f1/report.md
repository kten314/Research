# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.159 | 0.480 | 0.120 | 0.815 | 0.60 | 141/334 | 44.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs38): Brier 0.0468, ECE 0.0378, reservoir fraction 0.058.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 34 | 0.05 | 0.00 |
| 0.1-0.2 | 61 | 0.16 | 0.03 |
| 0.2-0.3 | 35 | 0.25 | 0.09 |
| 0.3-0.4 | 63 | 0.34 | 0.29 |
| 0.4-0.5 | 26 | 0.44 | 0.27 |
| 0.5-0.6 | 53 | 0.53 | 0.36 |
| 0.6-0.7 | 36 | 0.65 | 0.50 |
| 0.7-0.8 | 12 | 0.75 | 0.83 |
| 0.8-0.9 | 12 | 0.84 | 0.67 |
| 0.9-1.0 | 2 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0140 [-0.0629, +0.0431]
- lineament_between_candidate_and_nearest_well: -0.0091 [-0.0149, +0.0303]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**ccs38 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0120 [-0.0369, +0.0475]
- lineament_between_candidate_and_nearest_well: -0.0070 [-0.0158, +0.0167]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
