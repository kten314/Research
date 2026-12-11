# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.475 | 6.244 | 0.482 | 0.682 | 0.49 | 247/334 | 66.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.308 | 0.811 | 0.340 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.306 | 0.807 | 0.338 | 0.844 | 0.85 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (rk35): Brier 0.1642, ECE 0.1667, reservoir fraction 0.058.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 82 | 0.00 | 0.02 |
| 0.1-0.2 | 2 | 0.16 | 0.00 |
| 0.3-0.4 | 3 | 0.38 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 1 | 0.56 | 0.00 |
| 0.6-0.7 | 4 | 0.66 | 0.00 |
| 0.7-0.8 | 2 | 0.75 | 0.00 |
| 0.8-0.9 | 6 | 0.86 | 0.17 |
| 0.9-1.0 | 232 | 1.00 | 0.36 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1135 [-0.0572, +0.2904]
- lineament_between_candidate_and_nearest_well: -0.0088 [-0.0216, +0.0466]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0225 [-0.0122, +0.0807]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0100, +0.0236]

**rk35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0910 [-0.0790, +0.2202]
- lineament_between_candidate_and_nearest_well: -0.0026 [-0.0122, +0.0230]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
