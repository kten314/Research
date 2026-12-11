# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.166 | 0.468 | 0.125 | 0.844 | 0.63 | 145/334 | 38.2 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (c26): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 132 | 0.02 | 0.02 |
| 0.1-0.2 | 36 | 0.16 | 0.22 |
| 0.2-0.3 | 12 | 0.25 | 0.25 |
| 0.3-0.4 | 9 | 0.36 | 0.22 |
| 0.4-0.5 | 6 | 0.44 | 0.50 |
| 0.5-0.6 | 21 | 0.52 | 0.52 |
| 0.6-0.7 | 36 | 0.67 | 0.33 |
| 0.7-0.8 | 22 | 0.75 | 0.27 |
| 0.8-0.9 | 28 | 0.83 | 0.39 |
| 0.9-1.0 | 32 | 0.98 | 0.91 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0029 [-0.1093, +0.0705]
- lineament_between_candidate_and_nearest_well: +0.0259 [+0.0101, +0.0380] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**c26 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0062 [-0.0957, +0.0538]
- lineament_between_candidate_and_nearest_well: +0.0223 [+0.0026, +0.0308] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
