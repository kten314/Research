# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.076 | 0.262 | 0.170 | 0.981 | 0.91 | 52/266 | 8.6 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (tta27k): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 132 | 0.08 | 0.00 |
| 0.1-0.2 | 56 | 0.13 | 0.00 |
| 0.2-0.3 | 14 | 0.24 | 0.07 |
| 0.3-0.4 | 12 | 0.35 | 0.83 |
| 0.4-0.5 | 23 | 0.45 | 1.00 |
| 0.5-0.6 | 18 | 0.54 | 0.78 |
| 0.6-0.7 | 9 | 0.64 | 0.89 |
| 0.7-0.8 | 2 | 0.77 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0404 [-0.0908, +0.0039]
- lineament_between_candidate_and_nearest_well: -0.0384 [-0.0480, +0.0031]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**tta27k minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0532 [-0.0108, +0.1188]
- lineament_between_candidate_and_nearest_well: +0.0435 [-0.0063, +0.0520]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
