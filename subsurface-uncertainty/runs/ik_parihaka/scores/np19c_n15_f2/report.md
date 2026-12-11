# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.228 | 0.710 | 0.176 | 0.610 | 0.29 | 68/273 | 46.4 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19c): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 129 | 0.03 | 0.19 |
| 0.1-0.2 | 34 | 0.14 | 0.21 |
| 0.2-0.3 | 27 | 0.25 | 0.41 |
| 0.3-0.4 | 15 | 0.36 | 0.27 |
| 0.4-0.5 | 19 | 0.44 | 0.37 |
| 0.5-0.6 | 17 | 0.54 | 0.35 |
| 0.6-0.7 | 14 | 0.65 | 0.29 |
| 0.7-0.8 | 8 | 0.75 | 0.38 |
| 0.8-0.9 | 8 | 0.85 | 0.12 |
| 0.9-1.0 | 2 | 0.94 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0402 [-0.0409, +0.1189]
- lineament_between_candidate_and_nearest_well: -0.0367 [-0.0839, +0.0299]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**np19c minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0051 [-0.0378, +0.0456]
- lineament_between_candidate_and_nearest_well: -0.0156 [-0.0521, +0.0369]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
