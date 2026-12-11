# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.183 | 0.593 | 0.135 | 0.704 | 0.50 | 6/290 | 39.4 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19a): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 176 | 0.05 | 0.14 |
| 0.1-0.2 | 76 | 0.14 | 0.34 |
| 0.2-0.3 | 24 | 0.24 | 0.42 |
| 0.3-0.4 | 8 | 0.35 | 0.50 |
| 0.4-0.5 | 3 | 0.43 | 0.67 |
| 0.5-0.6 | 3 | 0.54 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0306 [-0.1165, +0.0644]
- lineament_between_candidate_and_nearest_well: -0.0991 [-0.2053, +0.0166]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**np19a minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0200, +0.0072]
- lineament_between_candidate_and_nearest_well: -0.0058 [-0.0168, +0.0033]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
