# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.068 | 0.250 | 0.149 | 0.981 | 0.91 | 57/266 | 6.6 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (tta27s): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 123 | 0.08 | 0.00 |
| 0.1-0.2 | 55 | 0.13 | 0.00 |
| 0.2-0.3 | 15 | 0.23 | 0.00 |
| 0.3-0.4 | 16 | 0.35 | 0.44 |
| 0.4-0.5 | 13 | 0.46 | 0.92 |
| 0.5-0.6 | 24 | 0.55 | 0.92 |
| 0.6-0.7 | 11 | 0.64 | 0.73 |
| 0.7-0.8 | 7 | 0.72 | 1.00 |
| 0.8-0.9 | 2 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0341 [-0.0716, +0.0045]
- lineament_between_candidate_and_nearest_well: -0.0283 [-0.0365, +0.0043]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**tta27s minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0596 [-0.0209, +0.1380]
- lineament_between_candidate_and_nearest_well: +0.0536 [-0.0051, +0.0643]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
