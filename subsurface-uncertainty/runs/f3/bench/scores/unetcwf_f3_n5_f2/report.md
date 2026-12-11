# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.065 | 0.213 | 0.107 | 0.989 | 0.97 | 133/348 | 18.0 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (unetcwf_f3): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 177 | 0.02 | 0.00 |
| 0.1-0.2 | 15 | 0.14 | 0.00 |
| 0.2-0.3 | 18 | 0.25 | 0.00 |
| 0.3-0.4 | 5 | 0.36 | 0.00 |
| 0.4-0.5 | 8 | 0.44 | 0.00 |
| 0.5-0.6 | 13 | 0.53 | 0.08 |
| 0.6-0.7 | 12 | 0.66 | 0.08 |
| 0.7-0.8 | 6 | 0.75 | 0.17 |
| 0.8-0.9 | 11 | 0.82 | 0.55 |
| 0.9-1.0 | 83 | 0.93 | 0.95 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0122 [-0.0731, +0.0623]
- lineament_between_candidate_and_nearest_well: +0.0021 [-0.0045, +0.0094]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**unetcwf_f3 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1322 [-0.0726, +0.1720]
- lineament_between_candidate_and_nearest_well: +0.0009 [-0.0172, +0.0048]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
