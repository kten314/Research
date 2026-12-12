# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.156 | 0.482 | 0.283 | 0.952 | 0.94 | 202/348 | 47.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs37): Brier 0.0442, ECE 0.0642, reservoir fraction 0.056.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 8 | 0.05 | 0.00 |
| 0.1-0.2 | 28 | 0.16 | 0.00 |
| 0.2-0.3 | 34 | 0.25 | 0.03 |
| 0.3-0.4 | 76 | 0.35 | 0.01 |
| 0.4-0.5 | 23 | 0.44 | 0.04 |
| 0.5-0.6 | 72 | 0.54 | 0.12 |
| 0.6-0.7 | 39 | 0.65 | 0.31 |
| 0.7-0.8 | 24 | 0.75 | 0.88 |
| 0.8-0.9 | 38 | 0.83 | 0.97 |
| 0.9-1.0 | 6 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0537 [+0.0243, +0.0693] *
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0072, +0.0261]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ccs37 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0384 [-0.0082, +0.0694]
- lineament_between_candidate_and_nearest_well: +0.0358 [-0.0083, +0.0527]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
