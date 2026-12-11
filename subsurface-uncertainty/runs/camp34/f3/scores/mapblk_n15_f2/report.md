# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.446 | 1.308 | 0.493 | 0.479 | 0.31 | 346/348 | 103.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.360 | 0.923 | 0.414 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.351 | 0.904 | 0.425 | 0.824 | 0.90 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapblk): Brier 0.1097, ECE 0.1217, reservoir fraction 0.056.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.3-0.4 | 2 | 0.38 | 0.00 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 27 | 0.54 | 0.26 |
| 0.6-0.7 | 100 | 0.67 | 0.30 |
| 0.7-0.8 | 81 | 0.75 | 0.23 |
| 0.8-0.9 | 117 | 0.84 | 0.24 |
| 0.9-1.0 | 18 | 0.96 | 0.22 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0594 [+0.0113, +0.1625] *
- lineament_between_candidate_and_nearest_well: +0.0725 [-0.0128, +0.0812]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0444 [+0.0110, +0.1047] *
- lineament_between_candidate_and_nearest_well: +0.0507 [-0.0078, +0.0552]

**ik_mapblk minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0150 [-0.0027, +0.0567]
- lineament_between_candidate_and_nearest_well: +0.0217 [-0.0074, +0.0260]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
