# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.110 | 0.697 | 0.141 | 0.867 | 0.86 | 49/290 | 16.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs40): Brier 0.0427, ECE 0.0465, reservoir fraction 0.037.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 104 | 0.03 | 0.09 |
| 0.1-0.2 | 74 | 0.16 | 0.00 |
| 0.2-0.3 | 28 | 0.25 | 0.11 |
| 0.3-0.4 | 35 | 0.33 | 0.37 |
| 0.4-0.5 | 14 | 0.44 | 0.79 |
| 0.5-0.6 | 20 | 0.53 | 0.95 |
| 0.6-0.7 | 7 | 0.63 | 1.00 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 3 | 0.83 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0135 [-0.0453, +0.0524]
- lineament_between_candidate_and_nearest_well: +0.0022 [-0.0084, +0.0214]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**ccs40 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0479 [-0.0111, +0.0977]
- lineament_between_candidate_and_nearest_well: -0.0106 [-0.0215, +0.0003]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
