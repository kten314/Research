# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.103 | 0.392 | 0.074 | 0.920 | 0.65 | 98/273 | 15.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (cck35): Brier 0.0621, ECE 0.0664, reservoir fraction 0.035.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 138 | 0.00 | 0.00 |
| 0.1-0.2 | 13 | 0.15 | 0.00 |
| 0.2-0.3 | 8 | 0.25 | 0.12 |
| 0.3-0.4 | 16 | 0.35 | 0.12 |
| 0.4-0.5 | 8 | 0.44 | 0.62 |
| 0.5-0.6 | 21 | 0.53 | 0.52 |
| 0.6-0.7 | 17 | 0.67 | 0.71 |
| 0.7-0.8 | 7 | 0.75 | 0.86 |
| 0.8-0.9 | 29 | 0.86 | 0.66 |
| 0.9-1.0 | 16 | 0.96 | 0.69 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0533 [-0.0366, +0.1285]
- lineament_between_candidate_and_nearest_well: -0.0257 [-0.0431, +0.0276]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**cck35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0181 [-0.0199, +0.1063]
- lineament_between_candidate_and_nearest_well: -0.0046 [-0.0116, +0.0369]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
