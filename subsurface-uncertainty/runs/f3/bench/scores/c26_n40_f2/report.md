# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.047 | 0.163 | 0.084 | 0.985 | 1.00 | 111/348 | 15.2 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (c26): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 172 | 0.01 | 0.00 |
| 0.1-0.2 | 29 | 0.15 | 0.03 |
| 0.2-0.3 | 11 | 0.25 | 0.00 |
| 0.3-0.4 | 25 | 0.34 | 0.20 |
| 0.4-0.5 | 14 | 0.44 | 0.07 |
| 0.5-0.6 | 17 | 0.53 | 0.18 |
| 0.6-0.7 | 5 | 0.62 | 0.60 |
| 0.7-0.8 | 8 | 0.75 | 1.00 |
| 0.8-0.9 | 22 | 0.86 | 1.00 |
| 0.9-1.0 | 45 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0111 [-0.0360, +0.0567]
- lineament_between_candidate_and_nearest_well: +0.0021 [-0.0076, +0.0197]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**c26 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0773 [-0.0167, +0.1091]
- lineament_between_candidate_and_nearest_well: +0.0603 [-0.0065, +0.1021]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
