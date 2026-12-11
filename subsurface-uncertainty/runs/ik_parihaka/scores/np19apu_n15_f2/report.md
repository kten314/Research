# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.181 | 0.546 | 0.041 | 0.628 | 0.36 | 23/273 | 39.4 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19apu): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 35 | 0.07 | 0.14 |
| 0.1-0.2 | 95 | 0.15 | 0.17 |
| 0.2-0.3 | 75 | 0.25 | 0.28 |
| 0.3-0.4 | 45 | 0.35 | 0.33 |
| 0.4-0.5 | 13 | 0.43 | 0.54 |
| 0.5-0.6 | 8 | 0.55 | 0.38 |
| 0.6-0.7 | 2 | 0.64 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0403 [-0.0538, +0.1197]
- lineament_between_candidate_and_nearest_well: -0.0402 [-0.0718, +0.0175]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**np19apu minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0052 [-0.0373, +0.0355]
- lineament_between_candidate_and_nearest_well: -0.0192 [-0.0372, +0.0176]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
