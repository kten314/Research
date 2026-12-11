# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.205 | 0.626 | 0.151 | 0.660 | 0.40 | 75/290 | 44.0 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19c): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 112 | 0.04 | 0.12 |
| 0.1-0.2 | 44 | 0.15 | 0.30 |
| 0.2-0.3 | 36 | 0.25 | 0.33 |
| 0.3-0.4 | 23 | 0.35 | 0.17 |
| 0.4-0.5 | 17 | 0.44 | 0.29 |
| 0.5-0.6 | 9 | 0.56 | 0.33 |
| 0.6-0.7 | 15 | 0.65 | 0.47 |
| 0.7-0.8 | 20 | 0.75 | 0.40 |
| 0.8-0.9 | 11 | 0.87 | 0.27 |
| 0.9-1.0 | 3 | 0.93 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0518 [-0.1073, +0.0089]
- lineament_between_candidate_and_nearest_well: -0.1174 [-0.1549, +0.0287]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**np19c minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0229 [-0.1176, +0.0278]
- lineament_between_candidate_and_nearest_well: -0.0241 [-0.0886, +0.0438]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
