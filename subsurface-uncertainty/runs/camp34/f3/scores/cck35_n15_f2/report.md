# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.508 | 3.899 | 0.570 | 0.754 | 0.91 | 315/348 | 91.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.360 | 0.923 | 0.414 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.351 | 0.904 | 0.425 | 0.824 | 0.90 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (cck35): Brier 0.1141, ECE 0.1298, reservoir fraction 0.056.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 10 | 0.04 | 0.10 |
| 0.1-0.2 | 5 | 0.14 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.35 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 25 | 0.53 | 0.12 |
| 0.6-0.7 | 22 | 0.66 | 0.05 |
| 0.7-0.8 | 21 | 0.75 | 0.05 |
| 0.8-0.9 | 51 | 0.85 | 0.06 |
| 0.9-1.0 | 194 | 0.98 | 0.40 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0982 [-0.0017, +0.1914]
- lineament_between_candidate_and_nearest_well: +0.0877 [-0.1246, +0.1098]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0444 [+0.0110, +0.1047] *
- lineament_between_candidate_and_nearest_well: +0.0507 [-0.0078, +0.0552]

**cck35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0538 [-0.0142, +0.0896]
- lineament_between_candidate_and_nearest_well: +0.0369 [-0.1168, +0.0558]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
