# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.183 | 0.549 | 0.059 | 0.624 | 0.35 | 29/273 | 43.8 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19a): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 29 | 0.06 | 0.07 |
| 0.1-0.2 | 92 | 0.15 | 0.22 |
| 0.2-0.3 | 93 | 0.25 | 0.28 |
| 0.3-0.4 | 30 | 0.36 | 0.37 |
| 0.4-0.5 | 23 | 0.44 | 0.26 |
| 0.5-0.6 | 4 | 0.56 | 0.25 |
| 0.6-0.7 | 1 | 0.63 | 1.00 |
| 0.7-0.8 | 1 | 0.76 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0700 [-0.1021, +0.0148]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.0683, +0.0054]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**np19a minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1059 [-0.1542, +0.0204]
- lineament_between_candidate_and_nearest_well: -0.0550 [-0.0992, +0.0042]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
