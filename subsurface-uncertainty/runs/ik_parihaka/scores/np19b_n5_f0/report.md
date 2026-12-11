# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.151 | 0.463 | 0.068 | 0.765 | 0.43 | 77/266 | 34.6 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19b): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 94 | 0.04 | 0.05 |
| 0.1-0.2 | 50 | 0.14 | 0.14 |
| 0.2-0.3 | 29 | 0.24 | 0.21 |
| 0.3-0.4 | 16 | 0.35 | 0.56 |
| 0.4-0.5 | 33 | 0.45 | 0.33 |
| 0.5-0.6 | 18 | 0.57 | 0.28 |
| 0.6-0.7 | 15 | 0.63 | 0.53 |
| 0.7-0.8 | 6 | 0.74 | 0.67 |
| 0.8-0.9 | 4 | 0.85 | 0.75 |
| 0.9-1.0 | 1 | 0.90 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0299 [-0.0744, +0.0191]
- lineament_between_candidate_and_nearest_well: -0.0469 [-0.0571, +0.0245]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**np19b minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0637 [-0.0329, +0.1454]
- lineament_between_candidate_and_nearest_well: +0.0350 [-0.0104, +0.0433]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
