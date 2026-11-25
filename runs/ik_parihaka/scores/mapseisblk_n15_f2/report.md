# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.080 | 0.281 | 0.083 | 0.952 | 0.76 | 74/273 | 12.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapseisblk): Brier 0.0558, ECE 0.0621, reservoir fraction 0.035.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 144 | 0.00 | 0.00 |
| 0.1-0.2 | 19 | 0.18 | 0.00 |
| 0.2-0.3 | 16 | 0.25 | 0.00 |
| 0.3-0.4 | 20 | 0.32 | 0.50 |
| 0.4-0.5 | 2 | 0.44 | 1.00 |
| 0.5-0.6 | 43 | 0.56 | 0.74 |
| 0.6-0.7 | 9 | 0.65 | 0.56 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 7 | 0.85 | 0.86 |
| 0.9-1.0 | 10 | 0.99 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0432 [-0.0120, +0.0864]
- lineament_between_candidate_and_nearest_well: -0.0280 [-0.0482, +0.0209]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ik_mapseisblk minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0081 [-0.0079, +0.0751]
- lineament_between_candidate_and_nearest_well: -0.0069 [-0.0241, +0.0333]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
