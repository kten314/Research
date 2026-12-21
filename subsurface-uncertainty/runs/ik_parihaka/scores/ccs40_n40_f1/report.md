# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.062 | 0.185 | 0.055 | 0.975 | 0.91 | 64/290 | 13.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs40): Brier 0.0344, ECE 0.0310, reservoir fraction 0.037.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 188 | 0.01 | 0.00 |
| 0.1-0.2 | 20 | 0.15 | 0.35 |
| 0.2-0.3 | 4 | 0.25 | 0.25 |
| 0.3-0.4 | 14 | 0.34 | 0.57 |
| 0.4-0.5 | 12 | 0.44 | 0.58 |
| 0.5-0.6 | 12 | 0.53 | 0.67 |
| 0.6-0.7 | 7 | 0.66 | 0.86 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 13 | 0.85 | 1.00 |
| 0.9-1.0 | 17 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0377 [-0.0281, +0.0840]
- lineament_between_candidate_and_nearest_well: -0.0320 [-0.0471, +0.0037]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**ccs40 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0218 [-0.0069, +0.0597]
- lineament_between_candidate_and_nearest_well: +0.0341 [-0.0280, +0.0691]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
