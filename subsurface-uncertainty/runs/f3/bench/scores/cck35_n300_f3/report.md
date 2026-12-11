# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.041 | 0.155 | 0.095 | 0.990 | 1.00 | 113/330 | 8.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (cck35): Brier 0.0391, ECE 0.0312, reservoir fraction 0.101.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 114 | 0.03 | 0.00 |
| 0.1-0.2 | 65 | 0.15 | 0.03 |
| 0.2-0.3 | 15 | 0.25 | 0.00 |
| 0.3-0.4 | 23 | 0.35 | 0.00 |
| 0.4-0.5 | 6 | 0.44 | 0.17 |
| 0.5-0.6 | 8 | 0.52 | 0.00 |
| 0.6-0.7 | 6 | 0.67 | 0.67 |
| 0.7-0.8 | 5 | 0.75 | 0.40 |
| 0.8-0.9 | 4 | 0.86 | 1.00 |
| 0.9-1.0 | 84 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0125 [-0.0397, +0.0044]
- lineament_between_candidate_and_nearest_well: +0.0028 [-0.0035, +0.0169]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**cck35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0087 [-0.1250, +0.0986]
- lineament_between_candidate_and_nearest_well: -0.0118 [-0.0455, +0.0295]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
