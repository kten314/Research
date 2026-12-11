# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.113 | 0.527 | 0.113 | 0.878 | 0.76 | 90/273 | 17.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapmlv): Brier 0.0730, ECE 0.0877, reservoir fraction 0.035.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 103 | 0.04 | 0.06 |
| 0.1-0.2 | 74 | 0.14 | 0.01 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 3 | 0.35 | 0.33 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 4 | 0.52 | 0.75 |
| 0.6-0.7 | 14 | 0.67 | 0.29 |
| 0.7-0.8 | 12 | 0.75 | 0.58 |
| 0.8-0.9 | 30 | 0.85 | 0.70 |
| 0.9-1.0 | 29 | 0.96 | 0.79 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0352 [-0.0973, +0.0746]
- lineament_between_candidate_and_nearest_well: -0.0123 [-0.0358, +0.0546]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**ik_mapmlv minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0711 [-0.1502, +0.0806]
- lineament_between_candidate_and_nearest_well: -0.0234 [-0.0517, +0.0400]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
