# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.066 | 0.623 | 0.076 | 0.949 | 0.97 | 113/348 | 15.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (rk35): Brier 0.0353, ECE 0.0353, reservoir fraction 0.056.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 231 | 0.00 | 0.02 |
| 0.1-0.2 | 1 | 0.12 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.34 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.50 |
| 0.5-0.6 | 1 | 0.50 | 0.00 |
| 0.6-0.7 | 19 | 0.63 | 0.05 |
| 0.9-1.0 | 89 | 1.00 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0033 [-0.0618, +0.0364]
- lineament_between_candidate_and_nearest_well: +0.0127 [-0.0037, +0.0600]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**rk35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0629 [-0.0402, +0.0888]
- lineament_between_candidate_and_nearest_well: +0.0708 [+0.0084, +0.1144] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
