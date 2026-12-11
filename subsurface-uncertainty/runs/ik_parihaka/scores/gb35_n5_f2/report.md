# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.328 | 1.143 | 0.373 | 0.784 | 0.51 | 184/273 | 46.8 | gb35: logit@10 |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (gb35): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 38 | 0.04 | 0.00 |
| 0.1-0.2 | 35 | 0.15 | 0.00 |
| 0.2-0.3 | 11 | 0.24 | 0.00 |
| 0.3-0.4 | 5 | 0.34 | 0.00 |
| 0.4-0.5 | 12 | 0.44 | 0.33 |
| 0.5-0.6 | 8 | 0.55 | 0.12 |
| 0.6-0.7 | 8 | 0.66 | 0.00 |
| 0.7-0.8 | 18 | 0.76 | 0.33 |
| 0.8-0.9 | 42 | 0.86 | 0.36 |
| 0.9-1.0 | 96 | 0.97 | 0.43 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0847 [-0.0065, +0.1513]
- lineament_between_candidate_and_nearest_well: -0.0369 [-0.0958, +0.0936]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**gb35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0489 [-0.0507, +0.1208]
- lineament_between_candidate_and_nearest_well: -0.0480 [-0.1105, +0.0889]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
