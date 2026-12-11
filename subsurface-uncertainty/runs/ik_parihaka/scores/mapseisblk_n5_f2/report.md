# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.170 | 0.514 | 0.041 | 0.701 | 0.40 | 40/273 | 39.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapseisblk): Brier 0.0629, ECE 0.0789, reservoir fraction 0.035.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 11 | 0.06 | 0.00 |
| 0.1-0.2 | 87 | 0.16 | 0.09 |
| 0.2-0.3 | 67 | 0.25 | 0.28 |
| 0.3-0.4 | 68 | 0.34 | 0.34 |
| 0.4-0.5 | 18 | 0.44 | 0.39 |
| 0.5-0.6 | 21 | 0.52 | 0.48 |
| 0.6-0.7 | 1 | 0.62 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0681 [-0.1324, +0.0565]
- lineament_between_candidate_and_nearest_well: -0.0187 [-0.0404, +0.0168]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**ik_mapseisblk minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1040 [-0.1827, +0.0629]
- lineament_between_candidate_and_nearest_well: -0.0298 [-0.0952, +0.0194]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
