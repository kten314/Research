# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.089 | 1.127 | 0.092 | 0.920 | 0.73 | 98/302 | 12.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.673 | 0.205 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.210 | 0.613 | 0.293 | 0.851 | 0.83 | 270/302 | 76.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (rk35): Brier 0.0561, ECE 0.0568, reservoir fraction 0.036.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 201 | 0.00 | 0.02 |
| 0.1-0.2 | 1 | 0.12 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 1 | 0.38 | 1.00 |
| 0.5-0.6 | 1 | 0.56 | 1.00 |
| 0.6-0.7 | 4 | 0.64 | 0.50 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |
| 0.9-1.0 | 89 | 1.00 | 0.78 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0007 [-0.0619, +0.1339]
- lineament_between_candidate_and_nearest_well: -0.0152 [-0.0534, +0.0231]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [+0.0184, +0.0385] *
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0105, +0.0041]

**rk35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0237 [-0.0902, +0.0966]
- lineament_between_candidate_and_nearest_well: -0.0118 [-0.0429, +0.0190]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
