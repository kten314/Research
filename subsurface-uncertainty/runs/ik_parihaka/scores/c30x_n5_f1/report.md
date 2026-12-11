# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.133 | 0.427 | 0.194 | 0.930 | 0.69 | 135/290 | 27.0 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (c26): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 11 | 0.06 | 0.00 |
| 0.1-0.2 | 72 | 0.15 | 0.00 |
| 0.2-0.3 | 24 | 0.25 | 0.00 |
| 0.3-0.4 | 48 | 0.34 | 0.02 |
| 0.4-0.5 | 30 | 0.44 | 0.17 |
| 0.5-0.6 | 24 | 0.53 | 0.29 |
| 0.6-0.7 | 24 | 0.65 | 0.71 |
| 0.7-0.8 | 14 | 0.75 | 0.43 |
| 0.8-0.9 | 27 | 0.84 | 0.70 |
| 0.9-1.0 | 16 | 0.94 | 0.94 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0597 [+0.0335, +0.1077] *
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0149, +0.0090]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**c26 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1210 [+0.0180, +0.1763] *
- lineament_between_candidate_and_nearest_well: -0.0171 [-0.0402, -0.0035] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
