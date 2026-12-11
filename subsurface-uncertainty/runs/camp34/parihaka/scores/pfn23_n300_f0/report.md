# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.030 | 0.138 | 0.049 | 0.977 | 0.91 | 67/266 | 3.6 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.285 | 0.764 | 0.339 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.260 | 0.714 | 0.318 | 0.793 | 0.55 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (pfn23): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 178 | 0.01 | 0.00 |
| 0.1-0.2 | 8 | 0.13 | 0.00 |
| 0.2-0.3 | 4 | 0.23 | 0.00 |
| 0.3-0.4 | 9 | 0.36 | 0.00 |
| 0.4-0.5 | 1 | 0.45 | 0.00 |
| 0.5-0.6 | 3 | 0.57 | 0.00 |
| 0.8-0.9 | 7 | 0.88 | 1.00 |
| 0.9-1.0 | 56 | 0.96 | 0.91 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0037 [-0.0248, +0.0104]
- lineament_between_candidate_and_nearest_well: -0.0015 [-0.0082, +0.0076]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0175 [-0.0026, +0.0284]
- lineament_between_candidate_and_nearest_well: -0.0022 [-0.0067, +0.0040]

**pfn23 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0370, +0.0024]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0062, +0.0135]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
