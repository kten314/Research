# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.029 | 0.102 | 0.052 | 0.994 | 1.00 | 103/330 | 5.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs38): Brier 0.0277, ECE 0.0194, reservoir fraction 0.101.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 177 | 0.01 | 0.00 |
| 0.1-0.2 | 26 | 0.14 | 0.04 |
| 0.2-0.3 | 6 | 0.25 | 0.33 |
| 0.3-0.4 | 18 | 0.34 | 0.00 |
| 0.4-0.5 | 3 | 0.44 | 0.67 |
| 0.5-0.6 | 6 | 0.53 | 0.33 |
| 0.6-0.7 | 3 | 0.62 | 0.00 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 10 | 0.84 | 0.90 |
| 0.9-1.0 | 78 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0146 [-0.0462, +0.0007]
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0018, +0.0187]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**ccs38 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0066 [-0.1225, +0.0956]
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0429, +0.0260]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
