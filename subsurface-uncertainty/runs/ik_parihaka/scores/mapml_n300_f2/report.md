# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.114 | 0.758 | 0.092 | 0.911 | 0.71 | 90/273 | 16.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapml): Brier 0.0456, ECE 0.0477, reservoir fraction 0.035.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 144 | 0.02 | 0.01 |
| 0.1-0.2 | 31 | 0.14 | 0.10 |
| 0.2-0.3 | 3 | 0.25 | 0.33 |
| 0.3-0.4 | 5 | 0.35 | 0.20 |
| 0.4-0.5 | 3 | 0.44 | 0.33 |
| 0.5-0.6 | 2 | 0.53 | 0.50 |
| 0.6-0.7 | 11 | 0.65 | 0.73 |
| 0.7-0.8 | 2 | 0.75 | 0.50 |
| 0.8-0.9 | 16 | 0.86 | 0.56 |
| 0.9-1.0 | 56 | 0.98 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0702 [-0.0030, +0.1052]
- lineament_between_candidate_and_nearest_well: -0.0100 [-0.0390, +0.0086]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**ik_mapml minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0494 [-0.0101, +0.0864]
- lineament_between_candidate_and_nearest_well: +0.0267 [-0.0002, +0.0362]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
