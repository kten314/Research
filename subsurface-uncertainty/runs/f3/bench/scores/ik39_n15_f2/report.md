# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.045 | 0.200 | 0.073 | 0.975 | 1.00 | 87/348 | 6.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik39): Brier 0.0181, ECE 0.0142, reservoir fraction 0.056.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 200 | 0.02 | 0.01 |
| 0.1-0.2 | 54 | 0.13 | 0.07 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 3 | 0.33 | 0.00 |
| 0.4-0.5 | 7 | 0.44 | 0.29 |
| 0.5-0.6 | 18 | 0.54 | 0.94 |
| 0.6-0.7 | 16 | 0.66 | 1.00 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 16 | 0.84 | 1.00 |
| 0.9-1.0 | 24 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0072 [-0.0380, +0.0445]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0095, +0.0261]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ik39 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0080 [-0.0339, +0.0291]
- lineament_between_candidate_and_nearest_well: +0.0211 [-0.0004, +0.0320]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
