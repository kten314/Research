# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.236 | 2.503 | 0.311 | 0.882 | 1.00 | 221/330 | 49.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapblk): Brier 0.0891, ECE 0.0859, reservoir fraction 0.101.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 73 | 0.00 | 0.00 |
| 0.1-0.2 | 3 | 0.15 | 0.00 |
| 0.3-0.4 | 33 | 0.37 | 0.00 |
| 0.4-0.5 | 44 | 0.44 | 0.00 |
| 0.5-0.6 | 10 | 0.56 | 0.00 |
| 0.6-0.7 | 13 | 0.63 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 1 | 0.88 | 0.00 |
| 0.9-1.0 | 152 | 1.00 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0585 [-0.0876, +0.2276]
- lineament_between_candidate_and_nearest_well: -0.0659 [-0.1693, +0.0264]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**ik_mapblk minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1059 [-0.2179, +0.3106]
- lineament_between_candidate_and_nearest_well: -0.0090 [-0.1821, +0.1742]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
