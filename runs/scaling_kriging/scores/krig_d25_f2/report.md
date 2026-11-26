# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.112 | 1.486 | 0.113 | 0.855 | 0.76 | 70/273 | 15.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapblk): Brier 0.0545, ECE 0.0571, reservoir fraction 0.035.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 203 | 0.00 | 0.07 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 5 | 0.88 | 0.60 |
| 0.9-1.0 | 63 | 1.00 | 0.76 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0577 [-0.0461, +0.1456]
- lineament_between_candidate_and_nearest_well: -0.0688 [-0.1094, +0.0314]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ik_mapblk minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0225 [-0.0302, +0.1364]
- lineament_between_candidate_and_nearest_well: -0.0477 [-0.0865, +0.0393]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
