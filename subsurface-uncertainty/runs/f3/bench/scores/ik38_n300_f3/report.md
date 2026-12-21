# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.040 | 0.146 | 0.079 | 0.992 | 1.00 | 111/330 | 8.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik38): Brier 0.0306, ECE 0.0217, reservoir fraction 0.101.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 139 | 0.03 | 0.00 |
| 0.1-0.2 | 45 | 0.15 | 0.02 |
| 0.2-0.3 | 17 | 0.25 | 0.06 |
| 0.3-0.4 | 18 | 0.35 | 0.06 |
| 0.4-0.5 | 12 | 0.44 | 0.17 |
| 0.5-0.6 | 13 | 0.52 | 0.46 |
| 0.6-0.7 | 9 | 0.65 | 1.00 |
| 0.9-1.0 | 77 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0139 [-0.0452, +0.0050]
- lineament_between_candidate_and_nearest_well: +0.0013 [-0.0051, +0.0167]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**ik38 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0073 [-0.1236, +0.0999]
- lineament_between_candidate_and_nearest_well: -0.0133 [-0.0470, +0.0289]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
