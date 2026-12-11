# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.045 | 0.293 | 0.064 | 0.966 | 1.00 | 58/290 | 7.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs36): Brier 0.0512, ECE 0.0538, reservoir fraction 0.037.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 218 | 0.00 | 0.03 |
| 0.1-0.2 | 6 | 0.15 | 0.17 |
| 0.2-0.3 | 3 | 0.25 | 0.67 |
| 0.3-0.4 | 5 | 0.34 | 0.60 |
| 0.4-0.5 | 4 | 0.44 | 1.00 |
| 0.5-0.6 | 5 | 0.53 | 1.00 |
| 0.6-0.7 | 7 | 0.65 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 18 | 0.85 | 1.00 |
| 0.9-1.0 | 22 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0215 [-0.0553, +0.0283]
- lineament_between_candidate_and_nearest_well: -0.0488 [-0.0884, +0.0129]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**ccs36 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0075 [-0.1112, +0.0758]
- lineament_between_candidate_and_nearest_well: +0.0445 [-0.0335, +0.1103]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
