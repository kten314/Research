# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.311 | 0.839 | 0.408 | 0.821 | 0.82 | 300/334 | 85.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.308 | 0.811 | 0.340 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.306 | 0.807 | 0.338 | 0.844 | 0.85 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs36): Brier 0.0743, ECE 0.0806, reservoir fraction 0.058.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 2 | 0.19 | 0.00 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 24 | 0.35 | 0.00 |
| 0.4-0.5 | 24 | 0.44 | 0.08 |
| 0.5-0.6 | 68 | 0.53 | 0.15 |
| 0.6-0.7 | 69 | 0.66 | 0.19 |
| 0.7-0.8 | 37 | 0.75 | 0.11 |
| 0.8-0.9 | 47 | 0.85 | 0.19 |
| 0.9-1.0 | 55 | 0.96 | 0.89 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1159 [-0.0110, +0.2191]
- lineament_between_candidate_and_nearest_well: -0.0092 [-0.0182, +0.0295]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0225 [-0.0122, +0.0807]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0100, +0.0236]

**ccs36 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0934 [-0.0328, +0.1754]
- lineament_between_candidate_and_nearest_well: -0.0030 [-0.0104, +0.0059]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
