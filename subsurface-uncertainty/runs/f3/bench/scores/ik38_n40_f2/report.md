# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.046 | 0.354 | 0.075 | 0.947 | 1.00 | 78/348 | 7.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik38): Brier 0.0221, ECE 0.0091, reservoir fraction 0.056.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 222 | 0.02 | 0.03 |
| 0.1-0.2 | 40 | 0.14 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.50 |
| 0.3-0.4 | 4 | 0.36 | 0.50 |
| 0.4-0.5 | 2 | 0.44 | 1.00 |
| 0.5-0.6 | 10 | 0.54 | 0.90 |
| 0.6-0.7 | 16 | 0.67 | 1.00 |
| 0.7-0.8 | 10 | 0.75 | 1.00 |
| 0.8-0.9 | 18 | 0.85 | 1.00 |
| 0.9-1.0 | 22 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0087 [-0.0365, +0.0064]
- lineament_between_candidate_and_nearest_well: -0.0135 [-0.0316, +0.0306]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**ik38 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0575 [-0.0156, +0.0928]
- lineament_between_candidate_and_nearest_well: +0.0446 [-0.0015, +0.0799]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
