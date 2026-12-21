# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.041 | 0.319 | 0.059 | 0.961 | 1.00 | 75/348 | 8.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs39): Brier 0.0220, ECE 0.0082, reservoir fraction 0.056.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 256 | 0.00 | 0.02 |
| 0.1-0.2 | 12 | 0.14 | 0.42 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 3 | 0.35 | 1.00 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 4 | 0.50 | 1.00 |
| 0.6-0.7 | 6 | 0.66 | 1.00 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 21 | 0.85 | 1.00 |
| 0.9-1.0 | 36 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0097 [-0.0351, +0.0011]
- lineament_between_candidate_and_nearest_well: -0.0138 [-0.0319, +0.0280]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**ccs39 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0565 [-0.0142, +0.0897]
- lineament_between_candidate_and_nearest_well: +0.0444 [+0.0000, +0.0796] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
