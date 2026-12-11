# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.056 | 0.201 | 0.118 | 0.994 | 0.98 | 96/290 | 10.4 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (c26): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 127 | 0.02 | 0.00 |
| 0.1-0.2 | 29 | 0.16 | 0.00 |
| 0.2-0.3 | 16 | 0.25 | 0.00 |
| 0.3-0.4 | 22 | 0.35 | 0.00 |
| 0.4-0.5 | 8 | 0.44 | 0.00 |
| 0.5-0.6 | 11 | 0.56 | 0.18 |
| 0.6-0.7 | 17 | 0.66 | 0.59 |
| 0.7-0.8 | 12 | 0.75 | 0.92 |
| 0.8-0.9 | 30 | 0.85 | 0.97 |
| 0.9-1.0 | 18 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0184 [-0.0084, +0.0234]
- lineament_between_candidate_and_nearest_well: -0.0345 [-0.0723, +0.0027]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**c26 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0025 [-0.0355, +0.0222]
- lineament_between_candidate_and_nearest_well: +0.0316 [-0.0531, +0.0855]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
