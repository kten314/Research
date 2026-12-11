# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.146 | 0.464 | 0.195 | 0.908 | 0.75 | 132/273 | 31.0 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (c26): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 2 | 0.06 | 0.00 |
| 0.1-0.2 | 53 | 0.17 | 0.00 |
| 0.2-0.3 | 40 | 0.25 | 0.00 |
| 0.3-0.4 | 46 | 0.34 | 0.11 |
| 0.4-0.5 | 25 | 0.44 | 0.20 |
| 0.5-0.6 | 32 | 0.53 | 0.09 |
| 0.6-0.7 | 27 | 0.66 | 0.63 |
| 0.7-0.8 | 22 | 0.75 | 0.73 |
| 0.8-0.9 | 19 | 0.83 | 0.74 |
| 0.9-1.0 | 7 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0171 [-0.0173, +0.0442]
- lineament_between_candidate_and_nearest_well: -0.0324 [-0.0567, +0.0378]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**c26 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0188 [-0.0615, +0.0502]
- lineament_between_candidate_and_nearest_well: -0.0435 [-0.0726, +0.0257]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
