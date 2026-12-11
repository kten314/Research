# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.136 | 0.387 | 0.090 | 0.863 | 0.58 | 109/273 | 27.8 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn23): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 129 | 0.01 | 0.00 |
| 0.1-0.2 | 5 | 0.16 | 0.00 |
| 0.2-0.3 | 17 | 0.25 | 0.41 |
| 0.3-0.4 | 11 | 0.36 | 0.36 |
| 0.4-0.5 | 14 | 0.45 | 0.36 |
| 0.5-0.6 | 20 | 0.55 | 0.40 |
| 0.6-0.7 | 27 | 0.65 | 0.48 |
| 0.7-0.8 | 24 | 0.76 | 0.58 |
| 0.8-0.9 | 23 | 0.84 | 0.61 |
| 0.9-1.0 | 3 | 0.92 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0428 [-0.0755, +0.1197]
- lineament_between_candidate_and_nearest_well: -0.0246 [-0.0383, +0.0223]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**pfn23 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0588, +0.0679]
- lineament_between_candidate_and_nearest_well: -0.0036 [-0.0112, +0.0331]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
