# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.077 | 0.271 | 0.144 | 0.968 | 1.00 | 120/348 | 18.8 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.360 | 0.923 | 0.414 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.351 | 0.904 | 0.425 | 0.824 | 0.90 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (pfn23): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 71 | 0.07 | 0.00 |
| 0.1-0.2 | 106 | 0.13 | 0.04 |
| 0.2-0.3 | 28 | 0.25 | 0.04 |
| 0.3-0.4 | 23 | 0.34 | 0.04 |
| 0.4-0.5 | 7 | 0.45 | 0.14 |
| 0.5-0.6 | 11 | 0.56 | 0.00 |
| 0.6-0.7 | 23 | 0.65 | 0.26 |
| 0.7-0.8 | 17 | 0.75 | 0.76 |
| 0.8-0.9 | 27 | 0.85 | 1.00 |
| 0.9-1.0 | 35 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0133 [-0.0162, +0.0824]
- lineament_between_candidate_and_nearest_well: +0.0053 [-0.0642, +0.0205]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0444 [+0.0110, +0.1047] *
- lineament_between_candidate_and_nearest_well: +0.0507 [-0.0078, +0.0552]

**pfn23 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0311 [-0.1094, +0.0509]
- lineament_between_candidate_and_nearest_well: -0.0454 [-0.0564, +0.0191]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
