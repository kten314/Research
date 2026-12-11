# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.281 | 1.129 | 0.280 | 0.552 | 0.16 | 41/334 | 66.6 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (np19c): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 225 | 0.02 | 0.26 |
| 0.1-0.2 | 38 | 0.15 | 0.45 |
| 0.2-0.3 | 18 | 0.24 | 0.39 |
| 0.3-0.4 | 12 | 0.34 | 0.25 |
| 0.4-0.5 | 8 | 0.44 | 0.12 |
| 0.5-0.6 | 10 | 0.56 | 0.10 |
| 0.6-0.7 | 4 | 0.66 | 0.00 |
| 0.7-0.8 | 12 | 0.75 | 0.00 |
| 0.8-0.9 | 5 | 0.84 | 0.00 |
| 0.9-1.0 | 2 | 0.96 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0265 [-0.1559, +0.0846]
- lineament_between_candidate_and_nearest_well: +0.0457 [+0.0274, +0.0740] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**np19c minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0298 [-0.1428, +0.0679]
- lineament_between_candidate_and_nearest_well: +0.0420 [-0.0057, +0.0680]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
