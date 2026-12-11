# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.168 | 1.831 | 0.166 | 0.838 | 0.57 | 98/290 | 25.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (rk35): Brier 0.0503, ECE 0.0507, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 182 | 0.00 | 0.04 |
| 0.1-0.2 | 1 | 0.12 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 1.00 |
| 0.3-0.4 | 6 | 0.32 | 0.50 |
| 0.4-0.5 | 4 | 0.44 | 0.50 |
| 0.5-0.6 | 10 | 0.52 | 0.80 |
| 0.6-0.7 | 7 | 0.65 | 0.43 |
| 0.7-0.8 | 5 | 0.75 | 0.20 |
| 0.8-0.9 | 3 | 0.83 | 0.33 |
| 0.9-1.0 | 69 | 1.00 | 0.59 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0813 [-0.0016, +0.1126]
- lineament_between_candidate_and_nearest_well: -0.0403 [-0.1171, +0.0377]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**rk35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0654 [-0.0083, +0.1149]
- lineament_between_candidate_and_nearest_well: +0.0258 [-0.0982, +0.0737]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
