# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.179 | 0.538 | 0.038 | 0.648 | 0.36 | 39/273 | 39.8 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19apu): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 16 | 0.08 | 0.06 |
| 0.1-0.2 | 75 | 0.16 | 0.19 |
| 0.2-0.3 | 85 | 0.25 | 0.21 |
| 0.3-0.4 | 58 | 0.34 | 0.31 |
| 0.4-0.5 | 25 | 0.43 | 0.44 |
| 0.5-0.6 | 10 | 0.55 | 0.40 |
| 0.6-0.7 | 4 | 0.65 | 0.25 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0476 [-0.0776, +0.0228]
- lineament_between_candidate_and_nearest_well: -0.0432 [-0.0649, +0.0133]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**np19apu minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0835 [-0.1303, +0.0285]
- lineament_between_candidate_and_nearest_well: -0.0543 [-0.0907, +0.0136]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
