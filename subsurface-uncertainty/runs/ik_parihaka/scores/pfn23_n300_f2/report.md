# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.085 | 0.265 | 0.087 | 0.959 | 0.82 | 105/273 | 15.2 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn23): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 142 | 0.01 | 0.00 |
| 0.1-0.2 | 16 | 0.14 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.00 |
| 0.3-0.4 | 3 | 0.35 | 0.00 |
| 0.4-0.5 | 10 | 0.45 | 0.10 |
| 0.5-0.6 | 9 | 0.53 | 0.33 |
| 0.6-0.7 | 8 | 0.63 | 0.50 |
| 0.7-0.8 | 8 | 0.76 | 0.62 |
| 0.8-0.9 | 32 | 0.86 | 0.62 |
| 0.9-1.0 | 39 | 0.94 | 0.87 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0678 [-0.0003, +0.0948]
- lineament_between_candidate_and_nearest_well: +0.0044 [-0.0109, +0.0232]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**pfn23 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0469 [-0.0074, +0.0843]
- lineament_between_candidate_and_nearest_well: +0.0411 [-0.0000, +0.0657]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
