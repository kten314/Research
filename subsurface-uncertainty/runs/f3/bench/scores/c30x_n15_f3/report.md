# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.110 | 0.361 | 0.114 | 0.935 | 0.88 | 145/330 | 22.2 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (c26): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 51 | 0.05 | 0.00 |
| 0.1-0.2 | 90 | 0.14 | 0.00 |
| 0.2-0.3 | 19 | 0.25 | 0.05 |
| 0.3-0.4 | 25 | 0.35 | 0.08 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 26 | 0.53 | 0.27 |
| 0.6-0.7 | 37 | 0.66 | 0.62 |
| 0.7-0.8 | 35 | 0.75 | 0.69 |
| 0.8-0.9 | 34 | 0.84 | 0.82 |
| 0.9-1.0 | 11 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0126 [-0.0380, +0.0346]
- lineament_between_candidate_and_nearest_well: +0.0195 [-0.0057, +0.0669]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**c26 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0329 [-0.0303, +0.1300]
- lineament_between_candidate_and_nearest_well: +0.0114 [-0.0613, +0.0749]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
