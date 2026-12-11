# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.060 | 0.195 | 0.110 | 0.996 | 0.96 | 92/266 | 13.6 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (c26): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 131 | 0.02 | 0.00 |
| 0.1-0.2 | 26 | 0.14 | 0.00 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 9 | 0.35 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 18 | 0.52 | 0.00 |
| 0.6-0.7 | 7 | 0.64 | 0.14 |
| 0.7-0.8 | 5 | 0.75 | 0.20 |
| 0.8-0.9 | 27 | 0.85 | 0.85 |
| 0.9-1.0 | 33 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0056 [-0.0040, +0.0439]
- lineament_between_candidate_and_nearest_well: +0.0043 [-0.0114, +0.0177]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**c26 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0178 [-0.0655, +0.0190]
- lineament_between_candidate_and_nearest_well: +0.0437 [-0.0086, +0.0760]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
