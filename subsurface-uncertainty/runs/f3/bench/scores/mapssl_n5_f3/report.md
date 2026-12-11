# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.196 | 1.627 | 0.288 | 0.907 | 0.94 | 263/330 | 66.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapssl): Brier 0.0957, ECE 0.0866, reservoir fraction 0.101.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 62 | 0.00 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.36 | 0.00 |
| 0.4-0.5 | 105 | 0.44 | 0.02 |
| 0.5-0.6 | 23 | 0.56 | 0.00 |
| 0.6-0.7 | 4 | 0.64 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 3 | 0.85 | 0.00 |
| 0.9-1.0 | 127 | 0.99 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0446 [-0.1966, +0.1138]
- lineament_between_candidate_and_nearest_well: -0.0540 [-0.1572, +0.0005]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**ik_mapssl minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2074 [-0.0759, +0.2894]
- lineament_between_candidate_and_nearest_well: -0.0398 [-0.1397, +0.0736]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
