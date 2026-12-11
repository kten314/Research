# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.123 | 0.413 | 0.262 | 0.986 | 0.97 | 162/348 | 29.6 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (c26): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 11 | 0.06 | 0.00 |
| 0.1-0.2 | 44 | 0.15 | 0.00 |
| 0.2-0.3 | 45 | 0.25 | 0.00 |
| 0.3-0.4 | 86 | 0.35 | 0.00 |
| 0.4-0.5 | 20 | 0.44 | 0.00 |
| 0.5-0.6 | 51 | 0.53 | 0.16 |
| 0.6-0.7 | 46 | 0.66 | 0.76 |
| 0.7-0.8 | 25 | 0.75 | 1.00 |
| 0.8-0.9 | 20 | 0.82 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0310 [-0.0147, +0.0513]
- lineament_between_candidate_and_nearest_well: -0.0004 [-0.0027, +0.0125]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**c26 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1509 [-0.0051, +0.1880]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0173, +0.0078]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
