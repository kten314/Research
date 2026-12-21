# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.026 | 0.094 | 0.038 | 0.994 | 1.00 | 101/330 | 4.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs40): Brier 0.0269, ECE 0.0181, reservoir fraction 0.101.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 187 | 0.01 | 0.01 |
| 0.1-0.2 | 19 | 0.14 | 0.00 |
| 0.2-0.3 | 12 | 0.25 | 0.17 |
| 0.3-0.4 | 11 | 0.35 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.50 |
| 0.5-0.6 | 3 | 0.56 | 0.67 |
| 0.6-0.7 | 4 | 0.62 | 0.25 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 8 | 0.84 | 0.88 |
| 0.9-1.0 | 78 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0149 [-0.0508, +0.0005]
- lineament_between_candidate_and_nearest_well: +0.0023 [-0.0010, +0.0224]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**ccs40 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0063 [-0.1216, +0.0954]
- lineament_between_candidate_and_nearest_well: -0.0123 [-0.0420, +0.0248]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
