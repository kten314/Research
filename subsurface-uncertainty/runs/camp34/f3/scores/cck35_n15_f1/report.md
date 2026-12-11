# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.166 | 0.477 | 0.198 | 0.848 | 0.82 | 192/334 | 55.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.267 | 0.727 | 0.273 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.265 | 0.723 | 0.272 | 0.662 | 0.55 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (cck35): Brier 0.0473, ECE 0.0424, reservoir fraction 0.058.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 45 | 0.04 | 0.00 |
| 0.1-0.2 | 51 | 0.15 | 0.02 |
| 0.2-0.3 | 11 | 0.25 | 0.00 |
| 0.3-0.4 | 35 | 0.35 | 0.34 |
| 0.4-0.5 | 37 | 0.44 | 0.24 |
| 0.5-0.6 | 56 | 0.53 | 0.09 |
| 0.6-0.7 | 32 | 0.65 | 0.16 |
| 0.7-0.8 | 5 | 0.75 | 0.20 |
| 0.8-0.9 | 30 | 0.84 | 0.73 |
| 0.9-1.0 | 32 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0308 [-0.0024, +0.0607]
- lineament_between_candidate_and_nearest_well: -0.0144 [-0.0424, +0.0353]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0052, +0.0101]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0050, +0.0362]

**cck35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0301 [-0.0065, +0.0659]
- lineament_between_candidate_and_nearest_well: -0.0127 [-0.0375, +0.0216]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
