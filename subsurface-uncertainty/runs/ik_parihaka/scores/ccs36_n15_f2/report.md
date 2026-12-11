# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.088 | 0.640 | 0.095 | 0.942 | 0.76 | 99/273 | 12.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs36): Brier 0.0633, ECE 0.0668, reservoir fraction 0.035.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 135 | 0.00 | 0.00 |
| 0.1-0.2 | 16 | 0.14 | 0.00 |
| 0.2-0.3 | 15 | 0.25 | 0.00 |
| 0.3-0.4 | 8 | 0.34 | 0.00 |
| 0.4-0.5 | 9 | 0.44 | 0.11 |
| 0.5-0.6 | 8 | 0.51 | 0.50 |
| 0.6-0.7 | 8 | 0.66 | 0.62 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 26 | 0.85 | 0.81 |
| 0.9-1.0 | 43 | 0.98 | 0.72 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0566 [-0.0234, +0.1346]
- lineament_between_candidate_and_nearest_well: -0.0115 [-0.0254, +0.0290]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ccs36 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0214 [-0.0071, +0.1295]
- lineament_between_candidate_and_nearest_well: +0.0095 [-0.0009, +0.0375]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
