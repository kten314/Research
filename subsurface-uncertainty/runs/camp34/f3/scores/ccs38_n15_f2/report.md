# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.237 | 0.662 | 0.312 | 0.850 | 0.80 | 270/348 | 75.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.360 | 0.923 | 0.414 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.351 | 0.904 | 0.425 | 0.824 | 0.90 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs38): Brier 0.0649, ECE 0.0895, reservoir fraction 0.056.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 6 | 0.01 | 0.00 |
| 0.1-0.2 | 9 | 0.17 | 0.11 |
| 0.2-0.3 | 11 | 0.25 | 0.18 |
| 0.3-0.4 | 52 | 0.35 | 0.00 |
| 0.4-0.5 | 31 | 0.44 | 0.06 |
| 0.5-0.6 | 75 | 0.53 | 0.12 |
| 0.6-0.7 | 84 | 0.65 | 0.21 |
| 0.7-0.8 | 29 | 0.75 | 0.52 |
| 0.8-0.9 | 45 | 0.83 | 0.78 |
| 0.9-1.0 | 6 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0985 [+0.0435, +0.1224] *
- lineament_between_candidate_and_nearest_well: +0.0020 [-0.0169, +0.0391]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0444 [+0.0110, +0.1047] *
- lineament_between_candidate_and_nearest_well: +0.0507 [-0.0078, +0.0552]

**ccs38 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0540 [+0.0100, +0.0813] *
- lineament_between_candidate_and_nearest_well: -0.0487 [-0.0536, +0.0374]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
