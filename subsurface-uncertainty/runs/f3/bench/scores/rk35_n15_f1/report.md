# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.168 | 1.763 | 0.171 | 0.769 | 0.73 | 87/334 | 34.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (rk35): Brier 0.0519, ECE 0.0500, reservoir fraction 0.058.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 222 | 0.00 | 0.13 |
| 0.1-0.2 | 10 | 0.17 | 0.20 |
| 0.2-0.3 | 10 | 0.25 | 0.10 |
| 0.3-0.4 | 5 | 0.31 | 0.60 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 11 | 0.54 | 0.18 |
| 0.6-0.7 | 3 | 0.65 | 0.00 |
| 0.7-0.8 | 6 | 0.75 | 0.17 |
| 0.8-0.9 | 9 | 0.84 | 0.89 |
| 0.9-1.0 | 57 | 0.99 | 0.72 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0190 [-0.0844, +0.0962]
- lineament_between_candidate_and_nearest_well: +0.0223 [+0.0061, +0.0404] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**rk35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0157 [-0.0708, +0.0795]
- lineament_between_candidate_and_nearest_well: +0.0187 [-0.0052, +0.0355]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
