# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.140 | 0.429 | 0.043 | 0.798 | 0.43 | 56/266 | 31.2 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19b): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 109 | 0.04 | 0.04 |
| 0.1-0.2 | 45 | 0.15 | 0.16 |
| 0.2-0.3 | 28 | 0.24 | 0.32 |
| 0.3-0.4 | 28 | 0.35 | 0.43 |
| 0.4-0.5 | 19 | 0.44 | 0.32 |
| 0.5-0.6 | 20 | 0.56 | 0.50 |
| 0.6-0.7 | 8 | 0.64 | 0.50 |
| 0.7-0.8 | 5 | 0.76 | 0.80 |
| 0.8-0.9 | 4 | 0.87 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0065 [-0.0229, +0.0816]
- lineament_between_candidate_and_nearest_well: -0.0106 [-0.0291, +0.0228]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**np19b minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0169 [-0.0256, +0.0014]
- lineament_between_candidate_and_nearest_well: +0.0288 [+0.0029, +0.0475] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
