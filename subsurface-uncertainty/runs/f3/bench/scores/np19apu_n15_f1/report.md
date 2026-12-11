# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.207 | 0.624 | 0.119 | 0.490 | 0.19 | 10/334 | 54.2 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (np19apu): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 54 | 0.07 | 0.26 |
| 0.1-0.2 | 120 | 0.16 | 0.28 |
| 0.2-0.3 | 93 | 0.25 | 0.28 |
| 0.3-0.4 | 57 | 0.34 | 0.19 |
| 0.4-0.5 | 7 | 0.43 | 0.14 |
| 0.5-0.6 | 1 | 0.52 | 0.00 |
| 0.6-0.7 | 2 | 0.64 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0139 [-0.1034, +0.1097]
- lineament_between_candidate_and_nearest_well: +0.0204 [-0.0017, +0.0532]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**np19apu minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0106 [-0.0897, +0.0930]
- lineament_between_candidate_and_nearest_well: +0.0168 [-0.0098, +0.0478]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
