# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.183 | 0.582 | 0.122 | 0.713 | 0.38 | 59/290 | 43.6 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19b): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 136 | 0.02 | 0.10 |
| 0.1-0.2 | 44 | 0.15 | 0.25 |
| 0.2-0.3 | 29 | 0.26 | 0.41 |
| 0.3-0.4 | 22 | 0.35 | 0.50 |
| 0.4-0.5 | 18 | 0.44 | 0.28 |
| 0.5-0.6 | 16 | 0.55 | 0.56 |
| 0.6-0.7 | 15 | 0.64 | 0.33 |
| 0.7-0.8 | 5 | 0.74 | 0.20 |
| 0.8-0.9 | 5 | 0.83 | 0.40 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0176 [-0.0597, +0.0504]
- lineament_between_candidate_and_nearest_well: -0.0827 [-0.1394, +0.0097]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**np19b minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0113 [-0.0462, +0.0640]
- lineament_between_candidate_and_nearest_well: +0.0106 [-0.0386, +0.0593]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
