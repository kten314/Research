# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.127 | 0.413 | 0.161 | 0.905 | 0.87 | 153/334 | 36.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik38): Brier 0.0342, ECE 0.0337, reservoir fraction 0.058.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 79 | 0.02 | 0.01 |
| 0.1-0.2 | 39 | 0.15 | 0.03 |
| 0.2-0.3 | 15 | 0.25 | 0.07 |
| 0.3-0.4 | 48 | 0.34 | 0.15 |
| 0.4-0.5 | 18 | 0.44 | 0.33 |
| 0.5-0.6 | 43 | 0.52 | 0.16 |
| 0.6-0.7 | 32 | 0.66 | 0.25 |
| 0.7-0.8 | 10 | 0.75 | 0.60 |
| 0.8-0.9 | 18 | 0.84 | 1.00 |
| 0.9-1.0 | 32 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0201 [-0.0298, +0.0495]
- lineament_between_candidate_and_nearest_well: -0.0007 [-0.0287, +0.0317]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**ik38 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0168 [-0.0204, +0.0327]
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0335, +0.0183]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
