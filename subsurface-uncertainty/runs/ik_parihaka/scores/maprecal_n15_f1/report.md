# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.036 | 0.129 | 0.074 | 0.997 | 1.00 | 84/290 | 5.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_maprecal): Brier 0.0494, ECE 0.0499, reservoir fraction 0.037.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 200 | 0.01 | 0.00 |
| 0.1-0.2 | 3 | 0.15 | 0.00 |
| 0.3-0.4 | 3 | 0.33 | 0.00 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 8 | 0.53 | 0.25 |
| 0.6-0.7 | 33 | 0.67 | 0.85 |
| 0.7-0.8 | 28 | 0.75 | 1.00 |
| 0.8-0.9 | 12 | 0.83 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0071 [-0.0125, +0.0473]
- lineament_between_candidate_and_nearest_well: -0.0282 [-0.0353, +0.0005]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**ik_maprecal minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0360 [-0.0799, +0.1282]
- lineament_between_candidate_and_nearest_well: +0.0651 [-0.0286, +0.1634]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
