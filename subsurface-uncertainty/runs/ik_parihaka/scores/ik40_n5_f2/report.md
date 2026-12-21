# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.226 | 0.645 | 0.172 | 0.486 | 0.13 | 131/273 | 61.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik40): Brier 0.0524, ECE 0.0702, reservoir fraction 0.035.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 1 | 0.06 | 0.00 |
| 0.1-0.2 | 26 | 0.17 | 0.31 |
| 0.2-0.3 | 27 | 0.25 | 0.11 |
| 0.3-0.4 | 88 | 0.34 | 0.28 |
| 0.4-0.5 | 57 | 0.44 | 0.26 |
| 0.5-0.6 | 56 | 0.52 | 0.25 |
| 0.6-0.7 | 16 | 0.64 | 0.12 |
| 0.7-0.8 | 2 | 0.75 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0403 [-0.0643, +0.0103]
- lineament_between_candidate_and_nearest_well: -0.0071 [-0.0420, +0.0069]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**ik40 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0762 [-0.1192, +0.0112]
- lineament_between_candidate_and_nearest_well: -0.0182 [-0.0642, +0.0096]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
