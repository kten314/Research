# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.135 | 0.766 | 0.134 | 0.809 | 0.67 | 75/290 | 22.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs38): Brier 0.0507, ECE 0.0569, reservoir fraction 0.037.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 77 | 0.02 | 0.12 |
| 0.1-0.2 | 63 | 0.16 | 0.03 |
| 0.2-0.3 | 35 | 0.25 | 0.09 |
| 0.3-0.4 | 40 | 0.33 | 0.15 |
| 0.4-0.5 | 25 | 0.44 | 0.52 |
| 0.5-0.6 | 30 | 0.51 | 0.67 |
| 0.6-0.7 | 14 | 0.65 | 0.86 |
| 0.7-0.8 | 3 | 0.75 | 0.67 |
| 0.8-0.9 | 2 | 0.81 | 1.00 |
| 0.9-1.0 | 1 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0158 [-0.0539, +0.0279]
- lineament_between_candidate_and_nearest_well: +0.0016 [-0.0208, +0.0195]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**ccs38 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0456 [-0.0081, +0.0801]
- lineament_between_candidate_and_nearest_well: -0.0112 [-0.0314, +0.0007]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
