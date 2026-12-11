# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.120 | 0.400 | 0.233 | 0.966 | 0.81 | 114/266 | 22.4 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (c26): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 44 | 0.05 | 0.00 |
| 0.1-0.2 | 31 | 0.15 | 0.00 |
| 0.2-0.3 | 28 | 0.25 | 0.00 |
| 0.3-0.4 | 49 | 0.34 | 0.00 |
| 0.4-0.5 | 14 | 0.44 | 0.00 |
| 0.5-0.6 | 20 | 0.53 | 0.00 |
| 0.6-0.7 | 19 | 0.66 | 0.37 |
| 0.7-0.8 | 25 | 0.75 | 0.88 |
| 0.8-0.9 | 22 | 0.84 | 0.91 |
| 0.9-1.0 | 14 | 0.94 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0141 [-0.0802, +0.0777]
- lineament_between_candidate_and_nearest_well: +0.0135 [-0.0075, +0.0395]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**c26 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1077 [-0.0809, +0.2444]
- lineament_between_candidate_and_nearest_well: +0.0954 [+0.0055, +0.1217] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
