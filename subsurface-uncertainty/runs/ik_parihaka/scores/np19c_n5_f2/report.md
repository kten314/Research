# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.223 | 0.672 | 0.169 | 0.623 | 0.27 | 76/273 | 47.6 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19c): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 115 | 0.04 | 0.18 |
| 0.1-0.2 | 40 | 0.15 | 0.17 |
| 0.2-0.3 | 24 | 0.26 | 0.42 |
| 0.3-0.4 | 18 | 0.34 | 0.33 |
| 0.4-0.5 | 17 | 0.45 | 0.35 |
| 0.5-0.6 | 22 | 0.55 | 0.27 |
| 0.6-0.7 | 16 | 0.66 | 0.31 |
| 0.7-0.8 | 8 | 0.75 | 0.38 |
| 0.8-0.9 | 10 | 0.84 | 0.20 |
| 0.9-1.0 | 3 | 0.93 | 0.33 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0480 [-0.1038, +0.0544]
- lineament_between_candidate_and_nearest_well: -0.0501 [-0.0888, +0.0201]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**np19c minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0838 [-0.1479, +0.0562]
- lineament_between_candidate_and_nearest_well: -0.0612 [-0.1077, +0.0147]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
