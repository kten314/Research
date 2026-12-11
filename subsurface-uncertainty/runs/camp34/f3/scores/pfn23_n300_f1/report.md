# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.096 | 0.309 | 0.079 | 0.890 | 0.87 | 75/334 | 24.2 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.303 | 0.801 | 0.333 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.282 | 0.757 | 0.355 | 0.722 | 0.58 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (pfn23): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 174 | 0.03 | 0.08 |
| 0.1-0.2 | 35 | 0.15 | 0.20 |
| 0.2-0.3 | 39 | 0.24 | 0.15 |
| 0.3-0.4 | 11 | 0.35 | 0.18 |
| 0.4-0.5 | 6 | 0.45 | 0.00 |
| 0.5-0.6 | 5 | 0.55 | 0.00 |
| 0.6-0.7 | 5 | 0.66 | 0.20 |
| 0.7-0.8 | 8 | 0.75 | 0.75 |
| 0.8-0.9 | 9 | 0.86 | 1.00 |
| 0.9-1.0 | 42 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0330 [-0.0441, +0.0615]
- lineament_between_candidate_and_nearest_well: +0.0021 [-0.0325, +0.0520]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [+0.0164, +0.0475] *
- lineament_between_candidate_and_nearest_well: -0.0076 [-0.0243, -0.0004] *

**pfn23 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0002 [-0.0876, +0.0304]
- lineament_between_candidate_and_nearest_well: +0.0097 [-0.0207, +0.0637]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
