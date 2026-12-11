# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.089 | 0.325 | 0.200 | 0.977 | 0.94 | 136/348 | 23.2 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.309 | 0.814 | 0.347 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.308 | 0.811 | 0.349 | 0.929 | 0.93 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (pfn23): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 95 | 0.17 | 0.00 |
| 0.2-0.3 | 52 | 0.25 | 0.00 |
| 0.3-0.4 | 62 | 0.35 | 0.05 |
| 0.4-0.5 | 48 | 0.44 | 0.08 |
| 0.5-0.6 | 3 | 0.51 | 0.00 |
| 0.7-0.8 | 6 | 0.76 | 1.00 |
| 0.8-0.9 | 30 | 0.84 | 0.80 |
| 0.9-1.0 | 52 | 0.96 | 0.98 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0268 [-0.0544, +0.1120]
- lineament_between_candidate_and_nearest_well: -0.0108 [-0.0187, +0.0330]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0661 [+0.0000, +0.0856] *
- lineament_between_candidate_and_nearest_well: +0.0074 [-0.0067, +0.1025]

**pfn23 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0393 [-0.0779, +0.1120]
- lineament_between_candidate_and_nearest_well: -0.0182 [-0.1032, -0.0047] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
