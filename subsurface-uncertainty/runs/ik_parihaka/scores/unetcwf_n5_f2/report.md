# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.180 | 0.551 | 0.061 | 0.616 | 0.42 | 14/273 | 38.8 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (unetcwf): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 70 | 0.08 | 0.19 |
| 0.1-0.2 | 84 | 0.16 | 0.19 |
| 0.2-0.3 | 70 | 0.29 | 0.23 |
| 0.3-0.4 | 35 | 0.39 | 0.43 |
| 0.4-0.5 | 11 | 0.47 | 0.55 |
| 0.5-0.6 | 3 | 0.56 | 0.33 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1048 [-0.1582, +0.0148]
- lineament_between_candidate_and_nearest_well: -0.0355 [-0.1041, +0.0006]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**unetcwf minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1406 [-0.2103, +0.0208]
- lineament_between_candidate_and_nearest_well: -0.0466 [-0.1263, +0.0007]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
