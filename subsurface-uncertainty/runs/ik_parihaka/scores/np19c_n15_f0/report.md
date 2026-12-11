# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.157 | 0.492 | 0.102 | 0.768 | 0.47 | 43/266 | 31.0 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19c): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 139 | 0.03 | 0.08 |
| 0.1-0.2 | 39 | 0.14 | 0.21 |
| 0.2-0.3 | 20 | 0.25 | 0.50 |
| 0.3-0.4 | 25 | 0.34 | 0.32 |
| 0.4-0.5 | 6 | 0.46 | 0.33 |
| 0.5-0.6 | 9 | 0.54 | 0.44 |
| 0.6-0.7 | 10 | 0.64 | 0.90 |
| 0.7-0.8 | 9 | 0.74 | 0.44 |
| 0.8-0.9 | 7 | 0.83 | 0.29 |
| 0.9-1.0 | 2 | 0.93 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0044 [-0.0924, +0.0866]
- lineament_between_candidate_and_nearest_well: -0.0278 [-0.0806, +0.0253]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**np19c minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0275 [-0.0189, +0.1441]
- lineament_between_candidate_and_nearest_well: +0.0161 [-0.0031, +0.0270]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
