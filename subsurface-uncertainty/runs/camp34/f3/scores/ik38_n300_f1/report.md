# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.129 | 0.368 | 0.118 | 0.886 | 0.84 | 133/334 | 39.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.303 | 0.801 | 0.333 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.282 | 0.757 | 0.355 | 0.722 | 0.58 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik38): Brier 0.0313, ECE 0.0298, reservoir fraction 0.058.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 113 | 0.01 | 0.00 |
| 0.1-0.2 | 36 | 0.15 | 0.14 |
| 0.2-0.3 | 18 | 0.25 | 0.33 |
| 0.3-0.4 | 34 | 0.35 | 0.29 |
| 0.4-0.5 | 21 | 0.44 | 0.29 |
| 0.5-0.6 | 28 | 0.53 | 0.07 |
| 0.6-0.7 | 10 | 0.62 | 0.00 |
| 0.7-0.8 | 5 | 0.75 | 0.40 |
| 0.8-0.9 | 14 | 0.83 | 0.21 |
| 0.9-1.0 | 55 | 0.99 | 0.96 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0736 [+0.0230, +0.0928] *
- lineament_between_candidate_and_nearest_well: -0.0398 [-0.0876, +0.0175]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [+0.0164, +0.0475] *
- lineament_between_candidate_and_nearest_well: -0.0076 [-0.0243, -0.0004] *

**ik38 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0404 [+0.0036, +0.0531] *
- lineament_between_candidate_and_nearest_well: -0.0322 [-0.0731, +0.0180]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
