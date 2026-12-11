# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.265 | 3.246 | 0.261 | 0.765 | 0.31 | 119/273 | 33.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (rk35): Brier 0.0961, ECE 0.0975, reservoir fraction 0.035.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 144 | 0.00 | 0.07 |
| 0.1-0.2 | 2 | 0.19 | 1.00 |
| 0.2-0.3 | 4 | 0.25 | 0.25 |
| 0.3-0.4 | 4 | 0.36 | 0.00 |
| 0.4-0.5 | 3 | 0.44 | 0.33 |
| 0.5-0.6 | 7 | 0.54 | 0.43 |
| 0.6-0.7 | 4 | 0.66 | 0.75 |
| 0.7-0.8 | 3 | 0.75 | 0.33 |
| 0.8-0.9 | 1 | 0.81 | 0.00 |
| 0.9-1.0 | 101 | 1.00 | 0.46 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0113 [-0.0593, +0.0568]
- lineament_between_candidate_and_nearest_well: +0.0218 [-0.0149, +0.1119]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**rk35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0472 [-0.0731, +0.0629]
- lineament_between_candidate_and_nearest_well: +0.0107 [-0.0276, +0.0897]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
