# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.095 | 0.357 | 0.221 | 0.975 | 0.89 | 76/266 | 7.2 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.204 | 0.599 | 0.182 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.204 | 0.600 | 0.247 | 0.309 | 0.32 | 20/266 | 25.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (pfn23): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 30 | 0.18 | 0.00 |
| 0.2-0.3 | 139 | 0.24 | 0.00 |
| 0.3-0.4 | 20 | 0.35 | 0.00 |
| 0.4-0.5 | 15 | 0.45 | 0.33 |
| 0.5-0.6 | 23 | 0.55 | 0.83 |
| 0.6-0.7 | 13 | 0.65 | 1.00 |
| 0.7-0.8 | 15 | 0.75 | 0.80 |
| 0.8-0.9 | 11 | 0.83 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0286 [-0.0427, +0.0100]
- lineament_between_candidate_and_nearest_well: +0.0025 [-0.0003, +0.0267]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0599 [-0.0923, +0.0008]
- lineament_between_candidate_and_nearest_well: -0.0073 [-0.0113, +0.0402]

**pfn23 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0313 [-0.0429, +0.0893]
- lineament_between_candidate_and_nearest_well: +0.0098 [-0.0135, +0.0170]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
