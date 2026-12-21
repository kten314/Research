# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.044 | 0.161 | 0.082 | 0.994 | 0.97 | 94/290 | 9.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 0.738 | 0.299 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.241 | 0.674 | 0.313 | 0.875 | 0.84 | 283/290 | 85.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs38): Brier 0.0366, ECE 0.0357, reservoir fraction 0.037.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 138 | 0.03 | 0.00 |
| 0.1-0.2 | 44 | 0.15 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 7 | 0.35 | 0.00 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 15 | 0.53 | 0.13 |
| 0.6-0.7 | 5 | 0.66 | 0.60 |
| 0.7-0.8 | 4 | 0.75 | 0.50 |
| 0.8-0.9 | 12 | 0.84 | 0.83 |
| 0.9-1.0 | 55 | 0.98 | 0.96 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0205 [-0.0000, +0.0295]
- lineament_between_candidate_and_nearest_well: -0.0364 [-0.0578, -0.0002] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0333 [+0.0267, +0.0373] *
- lineament_between_candidate_and_nearest_well: +0.0014 [-0.0062, +0.0081]

**ccs38 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0128 [-0.0341, -0.0069] *
- lineament_between_candidate_and_nearest_well: -0.0378 [-0.0565, -0.0016] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
