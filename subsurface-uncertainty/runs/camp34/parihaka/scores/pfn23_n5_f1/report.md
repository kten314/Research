# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.136 | 0.440 | 0.309 | 0.992 | 1.00 | 164/290 | 37.6 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.495 | 1.275 | 0.559 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.495 | 1.273 | 0.560 | 0.975 | 0.88 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn23): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 6 | 0.19 | 0.00 |
| 0.2-0.3 | 67 | 0.23 | 0.00 |
| 0.3-0.4 | 51 | 0.36 | 0.00 |
| 0.4-0.5 | 46 | 0.44 | 0.00 |
| 0.5-0.6 | 38 | 0.55 | 0.05 |
| 0.6-0.7 | 20 | 0.65 | 0.35 |
| 0.7-0.8 | 18 | 0.76 | 0.94 |
| 0.8-0.9 | 32 | 0.84 | 1.00 |
| 0.9-1.0 | 12 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0302 [-0.1207, +0.1270]
- lineament_between_candidate_and_nearest_well: -0.0183 [-0.0212, -0.0015] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2054 [+0.0001, +0.2236] *
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0160, +0.0071]

**pfn23 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1752 [-0.2060, +0.1270]
- lineament_between_candidate_and_nearest_well: -0.0054 [-0.0194, +0.0017]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
