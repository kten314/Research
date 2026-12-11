# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.107 | 0.344 | 0.118 | 0.916 | 0.69 | 70/273 | 15.2 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.209 | 0.610 | 0.155 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.315 | 0.931 | 0.71 | 76/273 | 17.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn23): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 72 | 0.05 | 0.00 |
| 0.1-0.2 | 80 | 0.15 | 0.01 |
| 0.2-0.3 | 37 | 0.24 | 0.22 |
| 0.3-0.4 | 14 | 0.34 | 0.36 |
| 0.4-0.5 | 13 | 0.46 | 1.00 |
| 0.5-0.6 | 26 | 0.55 | 0.85 |
| 0.6-0.7 | 24 | 0.64 | 0.58 |
| 0.7-0.8 | 7 | 0.74 | 0.57 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0207 [-0.0303, +0.0645]
- lineament_between_candidate_and_nearest_well: +0.0107 [-0.0215, +0.0317]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0006 [-0.0403, +0.0270]
- lineament_between_candidate_and_nearest_well: +0.0049 [-0.0076, +0.0136]

**pfn23 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0213 [+0.0036, +0.0400] *
- lineament_between_candidate_and_nearest_well: +0.0058 [-0.0138, +0.0259]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
