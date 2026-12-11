# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.175 | 0.603 | 0.198 | 0.848 | 0.87 | 169/334 | 51.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.303 | 0.801 | 0.333 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.282 | 0.757 | 0.355 | 0.722 | 0.58 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (cck35): Brier 0.0401, ECE 0.0420, reservoir fraction 0.058.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 52 | 0.03 | 0.00 |
| 0.1-0.2 | 50 | 0.15 | 0.06 |
| 0.2-0.3 | 24 | 0.25 | 0.17 |
| 0.3-0.4 | 39 | 0.34 | 0.31 |
| 0.4-0.5 | 29 | 0.44 | 0.17 |
| 0.5-0.6 | 38 | 0.53 | 0.13 |
| 0.6-0.7 | 17 | 0.65 | 0.00 |
| 0.7-0.8 | 8 | 0.75 | 0.00 |
| 0.8-0.9 | 11 | 0.84 | 0.00 |
| 0.9-1.0 | 66 | 0.99 | 0.88 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1026 [+0.0454, +0.1275] *
- lineament_between_candidate_and_nearest_well: -0.0561 [-0.1064, +0.0236]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [+0.0164, +0.0475] *
- lineament_between_candidate_and_nearest_well: -0.0076 [-0.0243, -0.0004] *

**cck35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0695 [+0.0255, +0.0878] *
- lineament_between_candidate_and_nearest_well: -0.0485 [-0.0935, +0.0241]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
