# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.111 | 0.346 | 0.077 | 0.886 | 0.76 | 102/334 | 31.0 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.267 | 0.727 | 0.273 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.265 | 0.723 | 0.272 | 0.662 | 0.55 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (pfn23): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 105 | 0.03 | 0.01 |
| 0.1-0.2 | 35 | 0.16 | 0.06 |
| 0.2-0.3 | 38 | 0.25 | 0.21 |
| 0.3-0.4 | 53 | 0.35 | 0.26 |
| 0.4-0.5 | 45 | 0.45 | 0.31 |
| 0.5-0.6 | 17 | 0.55 | 0.41 |
| 0.6-0.7 | 6 | 0.65 | 1.00 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 9 | 0.87 | 1.00 |
| 0.9-1.0 | 20 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0197 [-0.0953, +0.0465]
- lineament_between_candidate_and_nearest_well: +0.0120 [+0.0004, +0.0272] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0052, +0.0101]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0050, +0.0362]

**pfn23 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0205 [-0.0984, +0.0517]
- lineament_between_candidate_and_nearest_well: +0.0137 [-0.0143, +0.0281]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
