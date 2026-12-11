# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.079 | 0.260 | 0.070 | 0.957 | 0.96 | 55/334 | 19.2 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (unetcwf_f3): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 224 | 0.02 | 0.04 |
| 0.1-0.2 | 35 | 0.14 | 0.34 |
| 0.2-0.3 | 16 | 0.25 | 0.38 |
| 0.3-0.4 | 4 | 0.32 | 1.00 |
| 0.4-0.5 | 2 | 0.45 | 1.00 |
| 0.5-0.6 | 1 | 0.52 | 1.00 |
| 0.6-0.7 | 4 | 0.63 | 1.00 |
| 0.7-0.8 | 4 | 0.77 | 1.00 |
| 0.8-0.9 | 8 | 0.84 | 1.00 |
| 0.9-1.0 | 36 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0260 [-0.1174, +0.0352]
- lineament_between_candidate_and_nearest_well: +0.0144 [+0.0019, +0.0270] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**unetcwf_f3 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0293 [-0.1050, +0.0185]
- lineament_between_candidate_and_nearest_well: +0.0108 [-0.0136, +0.0216]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
