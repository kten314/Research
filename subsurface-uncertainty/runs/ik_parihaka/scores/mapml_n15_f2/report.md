# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.112 | 1.021 | 0.116 | 0.930 | 0.75 | 98/273 | 16.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapml): Brier 0.0669, ECE 0.0766, reservoir fraction 0.035.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 139 | 0.02 | 0.00 |
| 0.1-0.2 | 21 | 0.17 | 0.05 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.32 | 0.27 |
| 0.4-0.5 | 6 | 0.44 | 0.33 |
| 0.5-0.6 | 7 | 0.54 | 0.14 |
| 0.6-0.7 | 2 | 0.69 | 0.50 |
| 0.7-0.8 | 3 | 0.75 | 0.67 |
| 0.8-0.9 | 11 | 0.85 | 0.73 |
| 0.9-1.0 | 69 | 0.99 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0753 [-0.0012, +0.1471]
- lineament_between_candidate_and_nearest_well: -0.0102 [-0.0230, +0.0305]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ik_mapml minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0401 [-0.0067, +0.1456]
- lineament_between_candidate_and_nearest_well: +0.0109 [-0.0013, +0.0371]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
