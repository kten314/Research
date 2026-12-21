# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.095 | 0.412 | 0.088 | 0.941 | 0.80 | 106/273 | 15.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs39): Brier 0.0551, ECE 0.0598, reservoir fraction 0.035.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 133 | 0.01 | 0.00 |
| 0.1-0.2 | 13 | 0.16 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.00 |
| 0.3-0.4 | 15 | 0.34 | 0.00 |
| 0.4-0.5 | 5 | 0.44 | 0.20 |
| 0.5-0.6 | 17 | 0.54 | 0.35 |
| 0.6-0.7 | 31 | 0.65 | 0.58 |
| 0.7-0.8 | 18 | 0.75 | 0.89 |
| 0.8-0.9 | 18 | 0.84 | 0.78 |
| 0.9-1.0 | 17 | 0.96 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0471 [-0.0316, +0.1111]
- lineament_between_candidate_and_nearest_well: -0.0187 [-0.0321, +0.0234]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ccs39 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0120 [-0.0148, +0.0856]
- lineament_between_candidate_and_nearest_well: +0.0024 [-0.0031, +0.0333]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
