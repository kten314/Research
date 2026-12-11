# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.542 | 5.748 | 0.622 | 0.740 | 0.94 | 348/348 | 104.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.309 | 0.814 | 0.347 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.308 | 0.811 | 0.349 | 0.929 | 0.93 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapblk): Brier 0.1233, ECE 0.1347, reservoir fraction 0.056.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.6-0.7 | 118 | 0.64 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 4 | 0.81 | 0.00 |
| 0.9-1.0 | 225 | 1.00 | 0.39 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2893 [-0.1123, +0.6642]
- lineament_between_candidate_and_nearest_well: -0.0175 [-0.0578, +0.2073]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0661 [+0.0000, +0.0856] *
- lineament_between_candidate_and_nearest_well: +0.0074 [-0.0067, +0.1025]

**ik_mapblk minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2232 [-0.1213, +0.6642]
- lineament_between_candidate_and_nearest_well: -0.0249 [-0.0568, +0.1082]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
