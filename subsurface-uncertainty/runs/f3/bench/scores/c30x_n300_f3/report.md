# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.066 | 0.237 | 0.154 | 0.992 | 1.00 | 132/330 | 15.0 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (c26): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 71 | 0.05 | 0.00 |
| 0.1-0.2 | 86 | 0.16 | 0.01 |
| 0.2-0.3 | 18 | 0.25 | 0.00 |
| 0.3-0.4 | 23 | 0.34 | 0.00 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 15 | 0.55 | 0.13 |
| 0.6-0.7 | 17 | 0.63 | 0.12 |
| 0.7-0.8 | 4 | 0.75 | 0.25 |
| 0.8-0.9 | 26 | 0.85 | 0.92 |
| 0.9-1.0 | 67 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0018 [-0.0286, +0.0307]
- lineament_between_candidate_and_nearest_well: -0.0112 [-0.0308, +0.0149]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**c26 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0194 [-0.1248, +0.1113]
- lineament_between_candidate_and_nearest_well: -0.0258 [-0.0692, +0.0309]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
