# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.593 | 2.878 | 0.633 | 0.499 | 0.22 | 286/290 | 86.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.495 | 1.275 | 0.559 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.495 | 1.273 | 0.560 | 0.975 | 0.88 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs38): Brier 0.1203, ECE 0.1344, reservoir fraction 0.037.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 4 | 0.00 | 0.00 |
| 0.5-0.6 | 2 | 0.50 | 0.00 |
| 0.6-0.7 | 6 | 0.69 | 0.17 |
| 0.7-0.8 | 15 | 0.75 | 0.00 |
| 0.8-0.9 | 142 | 0.85 | 0.30 |
| 0.9-1.0 | 121 | 0.96 | 0.21 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2514 [-0.1102, +0.2901]
- lineament_between_candidate_and_nearest_well: -0.0105 [-0.0133, +0.0156]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2054 [+0.0001, +0.2236] *
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0160, +0.0071]

**ccs38 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0460 [-0.1103, +0.0726]
- lineament_between_candidate_and_nearest_well: +0.0025 [-0.0027, +0.0173]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
