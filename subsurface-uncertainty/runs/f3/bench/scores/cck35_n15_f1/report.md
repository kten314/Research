# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.203 | 1.640 | 0.231 | 0.825 | 0.76 | 154/334 | 39.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (cck35): Brier 0.0582, ECE 0.0573, reservoir fraction 0.058.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 126 | 0.01 | 0.09 |
| 0.1-0.2 | 27 | 0.16 | 0.07 |
| 0.2-0.3 | 9 | 0.25 | 0.00 |
| 0.3-0.4 | 18 | 0.35 | 0.00 |
| 0.4-0.5 | 11 | 0.44 | 0.09 |
| 0.5-0.6 | 15 | 0.53 | 0.27 |
| 0.6-0.7 | 14 | 0.66 | 0.14 |
| 0.7-0.8 | 7 | 0.75 | 0.29 |
| 0.8-0.9 | 17 | 0.83 | 0.29 |
| 0.9-1.0 | 90 | 0.99 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0148 [-0.0697, +0.0282]
- lineament_between_candidate_and_nearest_well: -0.0048 [-0.0270, +0.0401]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**cck35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0181 [-0.0557, +0.0234]
- lineament_between_candidate_and_nearest_well: -0.0084 [-0.0286, +0.0176]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
