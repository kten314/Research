# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.278 | 1.220 | 0.272 | 0.557 | 0.21 | 36/334 | 64.6 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (np19c): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 236 | 0.02 | 0.27 |
| 0.1-0.2 | 35 | 0.14 | 0.31 |
| 0.2-0.3 | 18 | 0.24 | 0.39 |
| 0.3-0.4 | 9 | 0.35 | 0.33 |
| 0.4-0.5 | 6 | 0.46 | 0.17 |
| 0.5-0.6 | 12 | 0.54 | 0.08 |
| 0.6-0.7 | 3 | 0.68 | 0.00 |
| 0.7-0.8 | 8 | 0.73 | 0.00 |
| 0.8-0.9 | 5 | 0.83 | 0.00 |
| 0.9-1.0 | 2 | 0.94 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0312 [-0.1382, +0.0439]
- lineament_between_candidate_and_nearest_well: +0.0144 [+0.0000, +0.0951] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**np19c minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0523 [-0.0946, +0.0003]
- lineament_between_candidate_and_nearest_well: +0.0154 [+0.0058, +0.0464] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
