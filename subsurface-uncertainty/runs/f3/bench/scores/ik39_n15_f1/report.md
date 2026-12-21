# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.114 | 0.384 | 0.133 | 0.910 | 0.87 | 139/334 | 32.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik39): Brier 0.0339, ECE 0.0289, reservoir fraction 0.058.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 94 | 0.02 | 0.01 |
| 0.1-0.2 | 32 | 0.16 | 0.03 |
| 0.2-0.3 | 20 | 0.25 | 0.10 |
| 0.3-0.4 | 49 | 0.34 | 0.16 |
| 0.4-0.5 | 23 | 0.44 | 0.26 |
| 0.5-0.6 | 39 | 0.52 | 0.21 |
| 0.6-0.7 | 20 | 0.66 | 0.35 |
| 0.7-0.8 | 10 | 0.75 | 0.70 |
| 0.8-0.9 | 24 | 0.84 | 1.00 |
| 0.9-1.0 | 23 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0138 [-0.0387, +0.0460]
- lineament_between_candidate_and_nearest_well: +0.0001 [-0.0251, +0.0287]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**ik39 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0105 [-0.0251, +0.0292]
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0299, +0.0177]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
