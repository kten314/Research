# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.030 | 0.107 | 0.049 | 0.992 | 1.00 | 103/330 | 5.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs39): Brier 0.0282, ECE 0.0170, reservoir fraction 0.101.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 170 | 0.01 | 0.01 |
| 0.1-0.2 | 34 | 0.14 | 0.00 |
| 0.2-0.3 | 5 | 0.25 | 0.40 |
| 0.3-0.4 | 18 | 0.35 | 0.00 |
| 0.4-0.5 | 6 | 0.44 | 0.33 |
| 0.5-0.6 | 3 | 0.56 | 0.67 |
| 0.6-0.7 | 3 | 0.65 | 0.33 |
| 0.7-0.8 | 3 | 0.75 | 0.67 |
| 0.8-0.9 | 10 | 0.84 | 0.90 |
| 0.9-1.0 | 78 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0482, +0.0013]
- lineament_between_candidate_and_nearest_well: +0.0024 [-0.0009, +0.0223]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**ccs39 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0067 [-0.1223, +0.0962]
- lineament_between_candidate_and_nearest_well: -0.0121 [-0.0423, +0.0256]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
