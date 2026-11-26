# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.253 | 0.768 | 0.284 | 0.710 | 0.41 | 336/348 | 99.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_maprecal): Brier 0.0622, ECE 0.0594, reservoir fraction 0.056.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.3-0.4 | 12 | 0.38 | 0.00 |
| 0.4-0.5 | 73 | 0.44 | 0.00 |
| 0.5-0.6 | 175 | 0.52 | 0.34 |
| 0.6-0.7 | 71 | 0.63 | 0.27 |
| 0.7-0.8 | 9 | 0.75 | 0.67 |
| 0.8-0.9 | 4 | 0.86 | 0.50 |
| 0.9-1.0 | 4 | 1.00 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0535 [+0.0171, +0.0608] *
- lineament_between_candidate_and_nearest_well: +0.0022 [+0.0010, +0.0211] *

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**ik_maprecal minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1734 [+0.0034, +0.2217] *
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0157, +0.0181]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
