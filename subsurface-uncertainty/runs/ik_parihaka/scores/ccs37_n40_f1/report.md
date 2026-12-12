# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.061 | 0.211 | 0.071 | 0.978 | 0.90 | 91/290 | 12.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs37): Brier 0.0418, ECE 0.0416, reservoir fraction 0.037.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 134 | 0.02 | 0.00 |
| 0.1-0.2 | 39 | 0.15 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 19 | 0.34 | 0.21 |
| 0.4-0.5 | 14 | 0.44 | 0.29 |
| 0.5-0.6 | 19 | 0.53 | 0.53 |
| 0.6-0.7 | 16 | 0.64 | 0.69 |
| 0.7-0.8 | 8 | 0.75 | 1.00 |
| 0.8-0.9 | 25 | 0.85 | 0.96 |
| 0.9-1.0 | 9 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0262 [-0.0163, +0.0434]
- lineament_between_candidate_and_nearest_well: -0.0343 [-0.0707, -0.0006] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**ccs37 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0103 [-0.0106, +0.0310]
- lineament_between_candidate_and_nearest_well: +0.0318 [-0.0516, +0.0800]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
