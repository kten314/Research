# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.232 | 0.635 | 0.156 | 0.473 | 0.21 | 95/330 | 82.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_maprecal): Brier 0.0868, ECE 0.0630, reservoir fraction 0.101.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 27 | 0.00 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 207 | 0.38 | 0.40 |
| 0.4-0.5 | 21 | 0.44 | 0.00 |
| 0.5-0.6 | 18 | 0.56 | 0.06 |
| 0.6-0.7 | 43 | 0.62 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |
| 0.9-1.0 | 11 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0291 [-0.0517, +0.0864]
- lineament_between_candidate_and_nearest_well: +0.0115 [-0.0150, +0.0462]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**ik_maprecal minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1337 [+0.0056, +0.2154] *
- lineament_between_candidate_and_nearest_well: +0.0257 [-0.0161, +0.0796]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
