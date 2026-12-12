# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.276 | 0.745 | 0.370 | 0.856 | 0.86 | 307/348 | 90.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.360 | 0.923 | 0.414 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.351 | 0.904 | 0.425 | 0.824 | 0.90 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs37): Brier 0.0669, ECE 0.0904, reservoir fraction 0.056.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 7 | 0.04 | 0.00 |
| 0.1-0.2 | 7 | 0.17 | 0.14 |
| 0.2-0.3 | 7 | 0.25 | 0.29 |
| 0.3-0.4 | 20 | 0.36 | 0.00 |
| 0.4-0.5 | 29 | 0.44 | 0.03 |
| 0.5-0.6 | 77 | 0.53 | 0.09 |
| 0.6-0.7 | 85 | 0.65 | 0.11 |
| 0.7-0.8 | 39 | 0.75 | 0.21 |
| 0.8-0.9 | 63 | 0.84 | 0.73 |
| 0.9-1.0 | 14 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1014 [+0.0456, +0.1418] *
- lineament_between_candidate_and_nearest_well: +0.0210 [-0.0167, +0.0411]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0444 [+0.0110, +0.1047] *
- lineament_between_candidate_and_nearest_well: +0.0507 [-0.0078, +0.0552]

**ccs37 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0570 [+0.0268, +0.0792] *
- lineament_between_candidate_and_nearest_well: -0.0297 [-0.0383, +0.0397]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
