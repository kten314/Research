# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.191 | 0.581 | 0.071 | 0.550 | 0.31 | 37/273 | 42.0 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (unetcwf): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 87 | 0.10 | 0.23 |
| 0.1-0.2 | 94 | 0.19 | 0.20 |
| 0.3-0.4 | 55 | 0.32 | 0.27 |
| 0.4-0.5 | 29 | 0.43 | 0.38 |
| 0.5-0.6 | 8 | 0.51 | 0.25 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0341 [-0.1023, +0.1059]
- lineament_between_candidate_and_nearest_well: -0.0265 [-0.0492, +0.0172]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**unetcwf minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0010 [-0.0881, +0.0202]
- lineament_between_candidate_and_nearest_well: -0.0054 [-0.0148, +0.0209]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
