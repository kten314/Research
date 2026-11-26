# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.323 | 3.291 | 0.379 | 0.845 | 1.00 | 236/330 | 55.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapblk): Brier 0.1013, ECE 0.0998, reservoir fraction 0.101.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 66 | 0.01 | 0.00 |
| 0.1-0.2 | 14 | 0.16 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 7 | 0.34 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 11 | 0.55 | 0.00 |
| 0.6-0.7 | 34 | 0.69 | 0.00 |
| 0.7-0.8 | 9 | 0.75 | 0.00 |
| 0.8-0.9 | 10 | 0.85 | 0.00 |
| 0.9-1.0 | 170 | 1.00 | 0.57 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2033 [+0.0023, +0.3439] *
- lineament_between_candidate_and_nearest_well: -0.0796 [-0.0877, +0.0018]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**ik_mapblk minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2488 [-0.0273, +0.4305]
- lineament_between_candidate_and_nearest_well: -0.0876 [-0.1456, +0.0089]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
