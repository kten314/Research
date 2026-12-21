# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.041 | 0.178 | 0.120 | 0.990 | 0.92 | 63/266 | 2.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs40): Brier 0.0398, ECE 0.0434, reservoir fraction 0.035.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 103 | 0.03 | 0.00 |
| 0.1-0.2 | 71 | 0.15 | 0.00 |
| 0.2-0.3 | 20 | 0.25 | 0.00 |
| 0.3-0.4 | 9 | 0.32 | 0.00 |
| 0.5-0.6 | 3 | 0.56 | 0.67 |
| 0.6-0.7 | 19 | 0.66 | 0.95 |
| 0.7-0.8 | 19 | 0.75 | 0.89 |
| 0.8-0.9 | 17 | 0.83 | 0.94 |
| 0.9-1.0 | 5 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0060 [-0.0104, +0.0319]
- lineament_between_candidate_and_nearest_well: -0.0094 [-0.0130, +0.0054]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**ccs40 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0997 [+0.0059, +0.1992] *
- lineament_between_candidate_and_nearest_well: +0.0725 [-0.0071, +0.0870]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
