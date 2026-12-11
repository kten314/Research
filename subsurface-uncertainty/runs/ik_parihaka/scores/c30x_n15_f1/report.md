# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.094 | 0.294 | 0.143 | 0.978 | 0.98 | 40/290 | 18.0 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (c26): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 117 | 0.02 | 0.00 |
| 0.1-0.2 | 74 | 0.16 | 0.03 |
| 0.2-0.3 | 29 | 0.25 | 0.24 |
| 0.3-0.4 | 30 | 0.33 | 0.70 |
| 0.4-0.5 | 11 | 0.44 | 1.00 |
| 0.5-0.6 | 16 | 0.53 | 1.00 |
| 0.6-0.7 | 9 | 0.66 | 1.00 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0004 [-0.0325, +0.0433]
- lineament_between_candidate_and_nearest_well: -0.0580 [-0.1106, +0.0068]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**c26 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0285 [-0.0443, +0.0868]
- lineament_between_candidate_and_nearest_well: +0.0353 [-0.0297, +0.0881]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
