# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.151 | 0.463 | 0.071 | 0.764 | 0.43 | 69/266 | 34.4 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19b): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 79 | 0.04 | 0.05 |
| 0.1-0.2 | 63 | 0.14 | 0.13 |
| 0.2-0.3 | 32 | 0.25 | 0.19 |
| 0.3-0.4 | 23 | 0.36 | 0.52 |
| 0.4-0.5 | 25 | 0.44 | 0.32 |
| 0.5-0.6 | 20 | 0.56 | 0.30 |
| 0.6-0.7 | 13 | 0.63 | 0.54 |
| 0.7-0.8 | 6 | 0.74 | 0.67 |
| 0.8-0.9 | 4 | 0.85 | 0.75 |
| 0.9-1.0 | 1 | 0.90 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0269 [-0.0535, -0.0000] *
- lineament_between_candidate_and_nearest_well: +0.0004 [-0.0128, +0.0370]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**np19b minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0176 [-0.0329, +0.0201]
- lineament_between_candidate_and_nearest_well: +0.0240 [+0.0113, +0.0369] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
