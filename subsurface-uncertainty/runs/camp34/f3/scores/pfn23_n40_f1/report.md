# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.141 | 0.405 | 0.164 | 0.908 | 0.79 | 173/334 | 38.4 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.408 | 1.038 | 0.465 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.394 | 1.005 | 0.456 | 0.868 | 0.82 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (pfn23): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 99 | 0.01 | 0.00 |
| 0.1-0.2 | 10 | 0.15 | 0.00 |
| 0.2-0.3 | 21 | 0.26 | 0.10 |
| 0.3-0.4 | 29 | 0.34 | 0.07 |
| 0.4-0.5 | 28 | 0.45 | 0.11 |
| 0.5-0.6 | 35 | 0.55 | 0.40 |
| 0.6-0.7 | 29 | 0.65 | 0.31 |
| 0.7-0.8 | 43 | 0.75 | 0.42 |
| 0.8-0.9 | 13 | 0.84 | 0.92 |
| 0.9-1.0 | 27 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0724 [+0.0058, +0.1019] *
- lineament_between_candidate_and_nearest_well: +0.0106 [-0.0068, +0.0641]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0342 [-0.0375, +0.1775]
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0170, +0.1160]

**pfn23 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0381 [-0.0745, +0.0907]
- lineament_between_candidate_and_nearest_well: +0.0149 [-0.0512, +0.0247]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
