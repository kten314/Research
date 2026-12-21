# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.050 | 0.170 | 0.060 | 0.986 | 0.95 | 69/290 | 8.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik38): Brier 0.0361, ECE 0.0335, reservoir fraction 0.037.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 159 | 0.01 | 0.00 |
| 0.1-0.2 | 35 | 0.15 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.29 |
| 0.3-0.4 | 20 | 0.34 | 0.35 |
| 0.4-0.5 | 4 | 0.44 | 0.75 |
| 0.5-0.6 | 14 | 0.54 | 0.64 |
| 0.6-0.7 | 11 | 0.65 | 0.82 |
| 0.7-0.8 | 12 | 0.75 | 1.00 |
| 0.8-0.9 | 10 | 0.83 | 1.00 |
| 0.9-1.0 | 18 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0286 [-0.0124, +0.0556]
- lineament_between_candidate_and_nearest_well: -0.0247 [-0.0491, +0.0075]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**ik38 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0127 [-0.0058, +0.0416]
- lineament_between_candidate_and_nearest_well: +0.0414 [-0.0300, +0.0832]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
