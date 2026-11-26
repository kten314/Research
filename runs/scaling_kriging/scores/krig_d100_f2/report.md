# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.078 | 0.828 | 0.086 | 0.949 | 0.80 | 91/273 | 10.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapblk): Brier 0.0439, ECE 0.0444, reservoir fraction 0.035.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 174 | 0.00 | 0.01 |
| 0.1-0.2 | 3 | 0.15 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.38 | 0.00 |
| 0.4-0.5 | 5 | 0.44 | 0.00 |
| 0.5-0.6 | 4 | 0.52 | 0.50 |
| 0.6-0.7 | 5 | 0.64 | 1.00 |
| 0.7-0.8 | 4 | 0.75 | 0.50 |
| 0.8-0.9 | 3 | 0.85 | 0.67 |
| 0.9-1.0 | 70 | 1.00 | 0.79 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0593 [-0.0167, +0.1413]
- lineament_between_candidate_and_nearest_well: -0.0081 [-0.0239, +0.0309]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ik_mapblk minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0242 [-0.0055, +0.1483]
- lineament_between_candidate_and_nearest_well: +0.0130 [-0.0018, +0.0391]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
