# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.719 | 8.724 | 0.730 | 0.600 | 0.29 | 285/290 | 86.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.495 | 1.275 | 0.559 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.495 | 1.273 | 0.560 | 0.975 | 0.88 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (cck35): Brier 0.1280, ECE 0.1330, reservoir fraction 0.037.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 5 | 0.01 | 0.00 |
| 0.8-0.9 | 13 | 0.87 | 0.00 |
| 0.9-1.0 | 272 | 0.99 | 0.26 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.3131 [-0.0023, +0.3581]
- lineament_between_candidate_and_nearest_well: -0.0255 [-0.0299, +0.0064]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2054 [+0.0001, +0.2236] *
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0160, +0.0071]

**cck35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1077 [-0.0374, +0.1383]
- lineament_between_candidate_and_nearest_well: -0.0126 [-0.0243, +0.0000]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
