# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.043 | 0.373 | 0.110 | 0.979 | 0.91 | 71/266 | 5.2 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (c26): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 122 | 0.01 | 0.00 |
| 0.1-0.2 | 53 | 0.16 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 17 | 0.34 | 0.00 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 5 | 0.51 | 0.00 |
| 0.6-0.7 | 2 | 0.69 | 1.00 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 24 | 0.86 | 1.00 |
| 0.9-1.0 | 34 | 0.98 | 0.85 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0214 [+0.0019, +0.0958] *
- lineament_between_candidate_and_nearest_well: -0.0138 [-0.0213, +0.0058]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**c26 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0307 [-0.0033, +0.1322]
- lineament_between_candidate_and_nearest_well: +0.0099 [-0.0096, +0.0183]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
