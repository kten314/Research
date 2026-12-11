# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.121 | 0.463 | 0.194 | 0.961 | 1.00 | 193/330 | 42.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapssl): Brier 0.0381, ECE 0.0384, reservoir fraction 0.101.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 110 | 0.01 | 0.04 |
| 0.1-0.2 | 15 | 0.15 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 9 | 0.34 | 0.00 |
| 0.4-0.5 | 11 | 0.44 | 0.00 |
| 0.5-0.6 | 38 | 0.54 | 0.00 |
| 0.6-0.7 | 56 | 0.63 | 0.11 |
| 0.7-0.8 | 3 | 0.75 | 0.67 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |
| 0.9-1.0 | 84 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0817 [-0.0029, +0.1217]
- lineament_between_candidate_and_nearest_well: -0.0143 [-0.0377, +0.0125]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**ik_mapssl minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1029 [-0.1199, +0.2009]
- lineament_between_candidate_and_nearest_well: -0.0289 [-0.0592, +0.0235]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
