# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.192 | 1.156 | 0.167 | 0.705 | 0.45 | 83/290 | 40.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (cck35): Brier 0.0626, ECE 0.0647, reservoir fraction 0.037.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 149 | 0.01 | 0.13 |
| 0.1-0.2 | 27 | 0.15 | 0.26 |
| 0.2-0.3 | 13 | 0.25 | 0.08 |
| 0.3-0.4 | 18 | 0.33 | 0.44 |
| 0.4-0.5 | 10 | 0.44 | 0.50 |
| 0.5-0.6 | 16 | 0.52 | 0.25 |
| 0.6-0.7 | 22 | 0.65 | 0.27 |
| 0.7-0.8 | 6 | 0.75 | 0.50 |
| 0.8-0.9 | 14 | 0.83 | 0.50 |
| 0.9-1.0 | 15 | 0.95 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0423 [-0.0083, +0.0906]
- lineament_between_candidate_and_nearest_well: -0.0034 [-0.0189, +0.0276]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**cck35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1036 [-0.0090, +0.1628]
- lineament_between_candidate_and_nearest_well: -0.0162 [-0.0309, +0.0025]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
