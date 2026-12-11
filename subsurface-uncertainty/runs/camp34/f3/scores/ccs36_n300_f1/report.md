# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.203 | 1.004 | 0.227 | 0.872 | 0.82 | 186/334 | 46.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.303 | 0.801 | 0.333 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.282 | 0.757 | 0.355 | 0.722 | 0.58 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs36): Brier 0.0471, ECE 0.0520, reservoir fraction 0.058.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 100 | 0.02 | 0.00 |
| 0.1-0.2 | 11 | 0.16 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.17 |
| 0.3-0.4 | 31 | 0.34 | 0.19 |
| 0.4-0.5 | 12 | 0.44 | 0.25 |
| 0.5-0.6 | 31 | 0.53 | 0.16 |
| 0.6-0.7 | 32 | 0.65 | 0.34 |
| 0.7-0.8 | 15 | 0.75 | 0.20 |
| 0.8-0.9 | 13 | 0.84 | 0.00 |
| 0.9-1.0 | 83 | 0.99 | 0.70 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1424 [+0.0475, +0.2253] *
- lineament_between_candidate_and_nearest_well: -0.0684 [-0.1346, +0.0200]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [+0.0164, +0.0475] *
- lineament_between_candidate_and_nearest_well: -0.0076 [-0.0243, -0.0004] *

**ccs36 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1092 [+0.0256, +0.1887] *
- lineament_between_candidate_and_nearest_well: -0.0608 [-0.1217, +0.0205]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
