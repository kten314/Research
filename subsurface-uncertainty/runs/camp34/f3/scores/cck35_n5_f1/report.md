# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.408 | 1.649 | 0.492 | 0.754 | 0.48 | 307/334 | 88.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.308 | 0.811 | 0.340 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.306 | 0.807 | 0.338 | 0.844 | 0.85 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (cck35): Brier 0.0916, ECE 0.0978, reservoir fraction 0.058.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 2 | 0.19 | 0.00 |
| 0.2-0.3 | 5 | 0.25 | 0.00 |
| 0.3-0.4 | 20 | 0.34 | 0.00 |
| 0.4-0.5 | 9 | 0.44 | 0.00 |
| 0.5-0.6 | 22 | 0.53 | 0.00 |
| 0.6-0.7 | 51 | 0.66 | 0.06 |
| 0.7-0.8 | 42 | 0.75 | 0.21 |
| 0.8-0.9 | 121 | 0.84 | 0.39 |
| 0.9-1.0 | 62 | 0.97 | 0.45 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1804 [+0.0305, +0.2967] *
- lineament_between_candidate_and_nearest_well: -0.0131 [-0.0217, +0.0403]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0225 [-0.0122, +0.0807]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0100, +0.0236]

**cck35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1579 [+0.0088, +0.2160] *
- lineament_between_candidate_and_nearest_well: -0.0068 [-0.0116, +0.0167]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
