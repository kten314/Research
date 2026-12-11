# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.058 | 0.235 | 0.168 | 0.984 | 0.91 | 66/266 | 3.2 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (c26): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 79 | 0.05 | 0.00 |
| 0.1-0.2 | 68 | 0.14 | 0.00 |
| 0.2-0.3 | 24 | 0.25 | 0.00 |
| 0.3-0.4 | 29 | 0.34 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 6 | 0.54 | 0.83 |
| 0.6-0.7 | 34 | 0.67 | 0.97 |
| 0.7-0.8 | 13 | 0.75 | 0.69 |
| 0.8-0.9 | 11 | 0.83 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0190 [-0.0389, +0.0068]
- lineament_between_candidate_and_nearest_well: -0.0105 [-0.0143, -0.0007] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**c26 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0041 [-0.1085, +0.1987]
- lineament_between_candidate_and_nearest_well: +0.0334 [-0.0112, +0.0917]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
