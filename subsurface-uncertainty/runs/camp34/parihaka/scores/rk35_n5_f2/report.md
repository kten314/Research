# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.214 | 2.696 | 0.216 | 0.674 | 0.51 | 55/273 | 34.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.155 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.315 | 0.931 | 0.71 | 76/273 | 17.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (rk35): Brier 0.0760, ECE 0.0766, reservoir fraction 0.035.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 209 | 0.00 | 0.16 |
| 0.1-0.2 | 1 | 0.19 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.67 |
| 0.3-0.4 | 5 | 0.36 | 0.60 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 8 | 0.52 | 0.12 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 3 | 0.83 | 0.67 |
| 0.9-1.0 | 40 | 1.00 | 0.55 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0604 [-0.2425, +0.0547]
- lineament_between_candidate_and_nearest_well: +0.0505 [-0.0155, +0.0978]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0006 [-0.0403, +0.0270]
- lineament_between_candidate_and_nearest_well: +0.0049 [-0.0076, +0.0136]

**rk35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0599 [-0.2022, +0.0302]
- lineament_between_candidate_and_nearest_well: +0.0456 [-0.0079, +0.1050]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
