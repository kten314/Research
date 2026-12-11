# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.236 | 0.776 | 0.176 | 0.516 | 0.27 | 81/273 | 51.6 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19b): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 78 | 0.04 | 0.23 |
| 0.1-0.2 | 32 | 0.16 | 0.25 |
| 0.2-0.3 | 44 | 0.24 | 0.20 |
| 0.3-0.4 | 38 | 0.34 | 0.29 |
| 0.4-0.5 | 23 | 0.45 | 0.26 |
| 0.5-0.6 | 23 | 0.54 | 0.26 |
| 0.6-0.7 | 23 | 0.64 | 0.35 |
| 0.7-0.8 | 7 | 0.73 | 0.14 |
| 0.8-0.9 | 2 | 0.86 | 0.00 |
| 0.9-1.0 | 3 | 0.93 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0633 [-0.0299, +0.1532]
- lineament_between_candidate_and_nearest_well: -0.0384 [-0.0609, -0.0013] *

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**np19b minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0281 [-0.0221, +0.1062]
- lineament_between_candidate_and_nearest_well: -0.0173 [-0.0277, +0.0049]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
