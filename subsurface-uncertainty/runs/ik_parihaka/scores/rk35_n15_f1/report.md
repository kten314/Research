# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.183 | 2.028 | 0.178 | 0.727 | 0.59 | 54/290 | 32.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (rk35): Brier 0.0615, ECE 0.0626, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 216 | 0.00 | 0.13 |
| 0.1-0.2 | 6 | 0.12 | 0.33 |
| 0.2-0.3 | 7 | 0.25 | 0.71 |
| 0.3-0.4 | 7 | 0.32 | 0.43 |
| 0.4-0.5 | 5 | 0.44 | 0.20 |
| 0.5-0.6 | 2 | 0.56 | 0.50 |
| 0.6-0.7 | 2 | 0.69 | 0.50 |
| 0.8-0.9 | 8 | 0.87 | 0.25 |
| 0.9-1.0 | 37 | 1.00 | 0.70 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0118 [-0.0932, +0.0611]
- lineament_between_candidate_and_nearest_well: -0.1087 [-0.1971, +0.0449]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**rk35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0171 [-0.0855, +0.0604]
- lineament_between_candidate_and_nearest_well: -0.0155 [-0.0638, +0.0449]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
