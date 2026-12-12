# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.080 | 0.370 | 0.075 | 0.955 | 0.82 | 98/273 | 14.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs37): Brier 0.0429, ECE 0.0446, reservoir fraction 0.035.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 156 | 0.01 | 0.00 |
| 0.1-0.2 | 10 | 0.16 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 7 | 0.34 | 0.29 |
| 0.4-0.5 | 5 | 0.44 | 0.00 |
| 0.5-0.6 | 5 | 0.53 | 0.00 |
| 0.6-0.7 | 12 | 0.66 | 0.50 |
| 0.7-0.8 | 5 | 0.75 | 0.60 |
| 0.8-0.9 | 25 | 0.85 | 0.80 |
| 0.9-1.0 | 46 | 0.96 | 0.78 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0608 [-0.0001, +0.0992]
- lineament_between_candidate_and_nearest_well: +0.0013 [-0.0152, +0.0217]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**ccs37 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0399 [-0.0072, +0.0766]
- lineament_between_candidate_and_nearest_well: +0.0380 [-0.0002, +0.0659]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
