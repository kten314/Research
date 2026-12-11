# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.145 | 0.479 | 0.097 | 0.784 | 0.49 | 36/266 | 26.2 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19c): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 165 | 0.03 | 0.10 |
| 0.1-0.2 | 37 | 0.15 | 0.27 |
| 0.2-0.3 | 21 | 0.24 | 0.38 |
| 0.3-0.4 | 7 | 0.35 | 0.14 |
| 0.4-0.5 | 9 | 0.45 | 0.67 |
| 0.5-0.6 | 11 | 0.55 | 0.55 |
| 0.6-0.7 | 7 | 0.64 | 0.86 |
| 0.7-0.8 | 4 | 0.77 | 0.75 |
| 0.8-0.9 | 3 | 0.83 | 0.33 |
| 0.9-1.0 | 2 | 0.93 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0330 [-0.0058, +0.1426]
- lineament_between_candidate_and_nearest_well: -0.0399 [-0.0708, +0.0104]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**np19c minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0096 [-0.0090, +0.0636]
- lineament_between_candidate_and_nearest_well: -0.0005 [-0.0149, +0.0105]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
