# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.045 | 0.200 | 0.130 | 0.984 | 0.91 | 71/266 | 5.2 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (tta27s): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 105 | 0.06 | 0.00 |
| 0.1-0.2 | 44 | 0.15 | 0.00 |
| 0.2-0.3 | 29 | 0.24 | 0.00 |
| 0.3-0.4 | 17 | 0.35 | 0.00 |
| 0.4-0.5 | 6 | 0.44 | 0.00 |
| 0.5-0.6 | 2 | 0.55 | 0.00 |
| 0.7-0.8 | 4 | 0.78 | 1.00 |
| 0.8-0.9 | 36 | 0.86 | 0.94 |
| 0.9-1.0 | 23 | 0.92 | 0.87 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0152 [-0.0105, +0.0781]
- lineament_between_candidate_and_nearest_well: -0.0075 [-0.0136, +0.0151]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**tta27s minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0245 [-0.0144, +0.1145]
- lineament_between_candidate_and_nearest_well: +0.0161 [-0.0027, +0.0255]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
