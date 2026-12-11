# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.050 | 0.194 | 0.120 | 0.976 | 0.91 | 70/266 | 4.8 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.298 | 0.790 | 0.357 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.286 | 0.765 | 0.346 | 0.783 | 0.74 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (pfn23): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 149 | 0.03 | 0.00 |
| 0.1-0.2 | 27 | 0.15 | 0.00 |
| 0.2-0.3 | 14 | 0.25 | 0.00 |
| 0.3-0.4 | 6 | 0.34 | 0.00 |
| 0.4-0.5 | 7 | 0.44 | 0.29 |
| 0.5-0.6 | 4 | 0.58 | 0.75 |
| 0.6-0.7 | 17 | 0.65 | 0.94 |
| 0.7-0.8 | 30 | 0.74 | 1.00 |
| 0.8-0.9 | 10 | 0.85 | 0.70 |
| 0.9-1.0 | 2 | 0.91 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0055 [-0.0265, +0.0325]
- lineament_between_candidate_and_nearest_well: +0.0088 [+0.0014, +0.0217] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0191 [+0.0095, +0.0335] *
- lineament_between_candidate_and_nearest_well: +0.0082 [-0.0001, +0.0231]

**pfn23 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0136 [-0.0549, +0.0177]
- lineament_between_candidate_and_nearest_well: +0.0006 [-0.0115, +0.0190]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
