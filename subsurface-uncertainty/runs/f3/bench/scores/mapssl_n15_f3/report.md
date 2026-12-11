# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.230 | 2.151 | 0.323 | 0.893 | 1.00 | 246/330 | 60.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapssl): Brier 0.0897, ECE 0.0874, reservoir fraction 0.101.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 55 | 0.00 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 28 | 0.38 | 0.04 |
| 0.4-0.5 | 68 | 0.44 | 0.00 |
| 0.5-0.6 | 22 | 0.56 | 0.00 |
| 0.6-0.7 | 13 | 0.63 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 1 | 0.88 | 0.00 |
| 0.9-1.0 | 141 | 1.00 | 0.68 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1068 [+0.0322, +0.2573] *
- lineament_between_candidate_and_nearest_well: -0.0576 [-0.0685, +0.0183]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**ik_mapssl minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1522 [+0.0227, +0.3360] *
- lineament_between_candidate_and_nearest_well: -0.0656 [-0.1209, +0.0245]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
