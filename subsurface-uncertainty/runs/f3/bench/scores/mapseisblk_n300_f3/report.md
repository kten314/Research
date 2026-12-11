# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.113 | 0.342 | 0.189 | 0.984 | 1.00 | 193/330 | 40.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapseisblk): Brier 0.0402, ECE 0.0394, reservoir fraction 0.101.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 103 | 0.01 | 0.01 |
| 0.1-0.2 | 12 | 0.15 | 0.00 |
| 0.2-0.3 | 10 | 0.25 | 0.00 |
| 0.3-0.4 | 12 | 0.33 | 0.08 |
| 0.4-0.5 | 9 | 0.44 | 0.00 |
| 0.5-0.6 | 34 | 0.52 | 0.00 |
| 0.6-0.7 | 54 | 0.63 | 0.04 |
| 0.7-0.8 | 5 | 0.75 | 0.60 |
| 0.8-0.9 | 2 | 0.84 | 0.50 |
| 0.9-1.0 | 89 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0697 [-0.0061, +0.1045]
- lineament_between_candidate_and_nearest_well: -0.0149 [-0.0482, +0.0096]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**ik_mapseisblk minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0909 [-0.1219, +0.1893]
- lineament_between_candidate_and_nearest_well: -0.0294 [-0.0723, +0.0261]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
