# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.189 | 1.282 | 0.147 | 0.695 | 0.53 | 71/290 | 36.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapml): Brier 0.0545, ECE 0.0586, reservoir fraction 0.037.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 147 | 0.02 | 0.14 |
| 0.1-0.2 | 37 | 0.15 | 0.22 |
| 0.2-0.3 | 12 | 0.25 | 0.08 |
| 0.3-0.4 | 23 | 0.33 | 0.26 |
| 0.4-0.5 | 9 | 0.44 | 0.22 |
| 0.5-0.6 | 15 | 0.53 | 0.53 |
| 0.6-0.7 | 13 | 0.64 | 0.31 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 14 | 0.85 | 0.57 |
| 0.9-1.0 | 17 | 0.97 | 0.53 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0144 [-0.1198, +0.1168]
- lineament_between_candidate_and_nearest_well: -0.0991 [-0.2100, +0.0832]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**ik_mapml minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0146 [-0.1083, +0.1161]
- lineament_between_candidate_and_nearest_well: -0.0059 [-0.0775, +0.0785]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
