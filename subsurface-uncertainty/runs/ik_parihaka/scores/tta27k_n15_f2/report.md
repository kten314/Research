# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.097 | 0.294 | 0.069 | 0.930 | 0.71 | 104/273 | 15.8 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (tta27k): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 131 | 0.01 | 0.00 |
| 0.1-0.2 | 11 | 0.15 | 0.00 |
| 0.2-0.3 | 12 | 0.25 | 0.00 |
| 0.3-0.4 | 15 | 0.36 | 0.07 |
| 0.4-0.5 | 30 | 0.45 | 0.47 |
| 0.5-0.6 | 23 | 0.55 | 0.74 |
| 0.6-0.7 | 24 | 0.66 | 0.58 |
| 0.7-0.8 | 13 | 0.73 | 0.69 |
| 0.8-0.9 | 11 | 0.84 | 0.91 |
| 0.9-1.0 | 3 | 0.94 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0447 [-0.0299, +0.0996]
- lineament_between_candidate_and_nearest_well: -0.0196 [-0.0350, +0.0221]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**tta27k minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0096 [-0.0135, +0.0626]
- lineament_between_candidate_and_nearest_well: +0.0015 [-0.0039, +0.0345]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
