# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.206 | 1.502 | 0.169 | 0.681 | 0.47 | 75/290 | 40.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapmlv): Brier 0.0531, ECE 0.0564, reservoir fraction 0.037.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 153 | 0.01 | 0.14 |
| 0.1-0.2 | 28 | 0.14 | 0.18 |
| 0.2-0.3 | 15 | 0.25 | 0.47 |
| 0.3-0.4 | 19 | 0.35 | 0.21 |
| 0.4-0.5 | 14 | 0.44 | 0.29 |
| 0.5-0.6 | 10 | 0.54 | 0.50 |
| 0.6-0.7 | 13 | 0.67 | 0.31 |
| 0.7-0.8 | 9 | 0.75 | 0.78 |
| 0.8-0.9 | 16 | 0.83 | 0.44 |
| 0.9-1.0 | 13 | 0.99 | 0.38 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0180 [-0.1481, +0.1420]
- lineament_between_candidate_and_nearest_well: -0.0951 [-0.2134, +0.0999]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**ik_mapmlv minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0110 [-0.1202, +0.1413]
- lineament_between_candidate_and_nearest_well: -0.0018 [-0.0717, +0.0981]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
