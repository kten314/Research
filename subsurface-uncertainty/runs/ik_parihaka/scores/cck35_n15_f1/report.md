# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.073 | 0.328 | 0.094 | 0.966 | 0.97 | 48/290 | 14.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (cck35): Brier 0.0519, ECE 0.0548, reservoir fraction 0.037.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 210 | 0.01 | 0.03 |
| 0.1-0.2 | 13 | 0.16 | 0.31 |
| 0.2-0.3 | 7 | 0.25 | 0.57 |
| 0.3-0.4 | 12 | 0.35 | 0.75 |
| 0.4-0.5 | 9 | 0.44 | 0.89 |
| 0.5-0.6 | 9 | 0.52 | 1.00 |
| 0.6-0.7 | 6 | 0.66 | 1.00 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 9 | 0.83 | 1.00 |
| 0.9-1.0 | 10 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0229 [-0.0636, +0.0334]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1221, +0.0121]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**cck35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0060 [-0.0912, +0.0618]
- lineament_between_candidate_and_nearest_well: +0.0272 [-0.0376, +0.0766]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
