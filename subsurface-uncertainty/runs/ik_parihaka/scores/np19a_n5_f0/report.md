# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.123 | 0.376 | 0.104 | 0.905 | 0.72 | 20/266 | 25.8 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19a): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 151 | 0.05 | 0.03 |
| 0.1-0.2 | 59 | 0.14 | 0.22 |
| 0.2-0.3 | 26 | 0.24 | 0.54 |
| 0.3-0.4 | 10 | 0.36 | 0.90 |
| 0.4-0.5 | 11 | 0.46 | 0.82 |
| 0.5-0.6 | 6 | 0.54 | 0.83 |
| 0.6-0.7 | 2 | 0.67 | 1.00 |
| 0.8-0.9 | 1 | 0.87 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0699 [-0.1663, +0.0058]
- lineament_between_candidate_and_nearest_well: -0.0723 [-0.0894, +0.0034]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**np19a minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0237 [+0.0012, +0.0621] *
- lineament_between_candidate_and_nearest_well: +0.0095 [-0.0068, +0.0106]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
