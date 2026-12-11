# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.112 | 1.027 | 0.126 | 0.930 | 0.73 | 98/273 | 16.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapml): Brier 0.0813, ECE 0.0951, reservoir fraction 0.035.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 131 | 0.03 | 0.00 |
| 0.1-0.2 | 26 | 0.16 | 0.04 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.31 | 0.27 |
| 0.4-0.5 | 6 | 0.44 | 0.33 |
| 0.5-0.6 | 8 | 0.55 | 0.12 |
| 0.6-0.7 | 3 | 0.67 | 0.67 |
| 0.7-0.8 | 3 | 0.75 | 0.33 |
| 0.8-0.9 | 10 | 0.84 | 0.90 |
| 0.9-1.0 | 68 | 0.99 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0118 [-0.0520, +0.0846]
- lineament_between_candidate_and_nearest_well: -0.0047 [-0.0349, +0.0669]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**ik_mapml minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0476 [-0.1053, +0.0894]
- lineament_between_candidate_and_nearest_well: -0.0158 [-0.0508, +0.0540]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
