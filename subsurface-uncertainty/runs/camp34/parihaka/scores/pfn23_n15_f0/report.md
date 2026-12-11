# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.054 | 0.206 | 0.115 | 0.982 | 0.91 | 69/266 | 4.4 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.436 | 1.101 | 0.515 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.431 | 1.090 | 0.511 | 0.440 | 0.13 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (pfn23): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 122 | 0.03 | 0.00 |
| 0.1-0.2 | 43 | 0.15 | 0.00 |
| 0.2-0.3 | 18 | 0.24 | 0.00 |
| 0.3-0.4 | 14 | 0.34 | 0.00 |
| 0.4-0.5 | 9 | 0.45 | 0.44 |
| 0.5-0.6 | 9 | 0.56 | 0.89 |
| 0.6-0.7 | 16 | 0.66 | 1.00 |
| 0.7-0.8 | 24 | 0.74 | 0.83 |
| 0.8-0.9 | 9 | 0.84 | 0.89 |
| 0.9-1.0 | 2 | 0.92 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0089 [-0.0416, +0.0669]
- lineament_between_candidate_and_nearest_well: -0.0179 [-0.0200, +0.0082]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0785, +0.2195]
- lineament_between_candidate_and_nearest_well: +0.0841 [-0.0001, +0.0990]

**pfn23 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0122 [-0.2611, +0.1393]
- lineament_between_candidate_and_nearest_well: -0.1020 [-0.1163, +0.0078]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
