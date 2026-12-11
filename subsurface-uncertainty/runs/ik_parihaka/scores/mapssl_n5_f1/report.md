# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.227 | 2.622 | 0.229 | 0.635 | 0.50 | 33/290 | 39.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapssl): Brier 0.0584, ECE 0.0594, reservoir fraction 0.037.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 245 | 0.00 | 0.20 |
| 0.1-0.2 | 5 | 0.15 | 0.20 |
| 0.2-0.3 | 3 | 0.25 | 0.67 |
| 0.3-0.4 | 4 | 0.38 | 0.50 |
| 0.5-0.6 | 3 | 0.56 | 0.00 |
| 0.6-0.7 | 2 | 0.66 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 3 | 0.88 | 0.33 |
| 0.9-1.0 | 24 | 0.99 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0166 [-0.0793, +0.1130]
- lineament_between_candidate_and_nearest_well: -0.0113 [-0.0927, +0.0429]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**ik_mapssl minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0447 [-0.0006, +0.0976]
- lineament_between_candidate_and_nearest_well: -0.0241 [-0.0927, +0.0109]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
