# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.139 | 1.297 | 0.137 | 0.910 | 0.70 | 133/334 | 24.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs36): Brier 0.0494, ECE 0.0477, reservoir fraction 0.058.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 164 | 0.01 | 0.01 |
| 0.1-0.2 | 14 | 0.16 | 0.07 |
| 0.2-0.3 | 10 | 0.25 | 0.10 |
| 0.3-0.4 | 13 | 0.34 | 0.23 |
| 0.4-0.5 | 5 | 0.44 | 0.20 |
| 0.5-0.6 | 6 | 0.52 | 0.17 |
| 0.6-0.7 | 7 | 0.67 | 0.43 |
| 0.7-0.8 | 6 | 0.75 | 0.17 |
| 0.8-0.9 | 4 | 0.83 | 0.75 |
| 0.9-1.0 | 105 | 0.99 | 0.69 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0298 [-0.1490, +0.0280]
- lineament_between_candidate_and_nearest_well: +0.0202 [-0.0022, +0.0415]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**ccs36 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0331 [-0.1390, +0.0113]
- lineament_between_candidate_and_nearest_well: +0.0166 [-0.0054, +0.0343]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
