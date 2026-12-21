# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.422 | 1.232 | 0.472 | 0.496 | 0.19 | 285/290 | 86.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.495 | 1.275 | 0.559 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.495 | 1.273 | 0.560 | 0.975 | 0.88 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs39): Brier 0.0949, ECE 0.1107, reservoir fraction 0.037.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 4 | 0.00 | 0.00 |
| 0.3-0.4 | 1 | 0.38 | 0.00 |
| 0.4-0.5 | 3 | 0.44 | 0.33 |
| 0.5-0.6 | 39 | 0.54 | 0.15 |
| 0.6-0.7 | 84 | 0.66 | 0.30 |
| 0.7-0.8 | 62 | 0.75 | 0.27 |
| 0.8-0.9 | 87 | 0.83 | 0.23 |
| 0.9-1.0 | 10 | 0.96 | 0.10 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1521 [-0.0515, +0.1686]
- lineament_between_candidate_and_nearest_well: -0.0131 [-0.0210, +0.0130]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2054 [+0.0001, +0.2236] *
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0160, +0.0071]

**ccs39 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0532 [-0.0616, -0.0004] *
- lineament_between_candidate_and_nearest_well: -0.0002 [-0.0151, +0.0075]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
