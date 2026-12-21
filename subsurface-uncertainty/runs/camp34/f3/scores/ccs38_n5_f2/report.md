# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.218 | 0.730 | 0.366 | 0.958 | 0.94 | 270/348 | 73.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.309 | 0.814 | 0.347 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.308 | 0.811 | 0.349 | 0.929 | 0.93 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs38): Brier 0.0775, ECE 0.1066, reservoir fraction 0.056.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 3 | 0.17 | 0.00 |
| 0.2-0.3 | 9 | 0.25 | 0.00 |
| 0.3-0.4 | 66 | 0.36 | 0.02 |
| 0.4-0.5 | 45 | 0.44 | 0.00 |
| 0.5-0.6 | 64 | 0.53 | 0.06 |
| 0.6-0.7 | 50 | 0.65 | 0.06 |
| 0.7-0.8 | 20 | 0.75 | 0.00 |
| 0.8-0.9 | 12 | 0.84 | 0.42 |
| 0.9-1.0 | 79 | 0.99 | 0.95 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1272 [+0.0400, +0.2738] *
- lineament_between_candidate_and_nearest_well: -0.0289 [-0.0337, +0.0666]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0661 [+0.0000, +0.0856] *
- lineament_between_candidate_and_nearest_well: +0.0074 [-0.0067, +0.1025]

**ccs38 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0611 [-0.0128, +0.2738]
- lineament_between_candidate_and_nearest_well: -0.0363 [-0.0791, -0.0136] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
