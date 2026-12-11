# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.145 | 0.911 | 0.156 | 0.853 | 0.75 | 12/273 | 37.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.155 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.315 | 0.931 | 0.71 | 76/273 | 17.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (cck35): Brier 0.0573, ECE 0.0641, reservoir fraction 0.035.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 203 | 0.00 | 0.07 |
| 0.1-0.2 | 2 | 0.19 | 0.50 |
| 0.2-0.3 | 10 | 0.25 | 0.90 |
| 0.3-0.4 | 46 | 0.34 | 0.76 |
| 0.4-0.5 | 10 | 0.44 | 0.60 |
| 0.5-0.6 | 2 | 0.53 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0300 [-0.0520, +0.1174]
- lineament_between_candidate_and_nearest_well: +0.0034 [-0.0385, +0.0328]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0006 [-0.0403, +0.0270]
- lineament_between_candidate_and_nearest_well: +0.0049 [-0.0076, +0.0136]

**cck35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0306 [-0.0272, +0.0904]
- lineament_between_candidate_and_nearest_well: -0.0015 [-0.0309, +0.0192]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
