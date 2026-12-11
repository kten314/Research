# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.141 | 0.437 | 0.066 | 0.822 | 0.51 | 63/266 | 28.0 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19c): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 121 | 0.03 | 0.04 |
| 0.1-0.2 | 38 | 0.14 | 0.11 |
| 0.2-0.3 | 23 | 0.25 | 0.26 |
| 0.3-0.4 | 21 | 0.35 | 0.52 |
| 0.4-0.5 | 16 | 0.44 | 0.44 |
| 0.5-0.6 | 11 | 0.55 | 0.55 |
| 0.6-0.7 | 7 | 0.66 | 0.29 |
| 0.7-0.8 | 12 | 0.76 | 0.83 |
| 0.8-0.9 | 14 | 0.86 | 0.50 |
| 0.9-1.0 | 3 | 0.94 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0155 [-0.0704, +0.0485]
- lineament_between_candidate_and_nearest_well: -0.0192 [-0.0311, +0.0292]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**np19c minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0781 [+0.0004, +0.1391] *
- lineament_between_candidate_and_nearest_well: +0.0626 [+0.0056, +0.0733] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
