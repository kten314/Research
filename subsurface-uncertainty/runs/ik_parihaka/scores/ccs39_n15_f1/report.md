# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.088 | 0.480 | 0.125 | 0.954 | 0.98 | 43/290 | 16.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs39): Brier 0.0431, ECE 0.0420, reservoir fraction 0.037.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 229 | 0.00 | 0.04 |
| 0.1-0.2 | 7 | 0.12 | 0.86 |
| 0.2-0.3 | 5 | 0.25 | 1.00 |
| 0.3-0.4 | 6 | 0.32 | 1.00 |
| 0.4-0.5 | 4 | 0.44 | 1.00 |
| 0.5-0.6 | 11 | 0.53 | 1.00 |
| 0.6-0.7 | 13 | 0.64 | 1.00 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 6 | 0.86 | 1.00 |
| 0.9-1.0 | 5 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0314 [-0.0767, +0.0288]
- lineament_between_candidate_and_nearest_well: -0.0861 [-0.1589, +0.0159]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**ccs39 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0024 [-0.0908, +0.0437]
- lineament_between_candidate_and_nearest_well: +0.0072 [-0.0508, +0.0398]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
