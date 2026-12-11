# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.044 | 0.154 | 0.076 | 0.992 | 0.97 | 115/348 | 12.8 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (unetcwf_f3): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 191 | 0.02 | 0.00 |
| 0.1-0.2 | 17 | 0.13 | 0.00 |
| 0.2-0.3 | 13 | 0.25 | 0.08 |
| 0.3-0.4 | 12 | 0.34 | 0.08 |
| 0.4-0.5 | 10 | 0.46 | 0.00 |
| 0.5-0.6 | 7 | 0.55 | 0.00 |
| 0.6-0.7 | 5 | 0.68 | 0.20 |
| 0.7-0.8 | 11 | 0.75 | 0.55 |
| 0.8-0.9 | 4 | 0.86 | 0.75 |
| 0.9-1.0 | 78 | 0.95 | 0.97 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0023 [-0.0504, +0.0310]
- lineament_between_candidate_and_nearest_well: +0.0092 [-0.0510, +0.0179]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**unetcwf_f3 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0640 [-0.0217, +0.0828]
- lineament_between_candidate_and_nearest_well: +0.0674 [-0.0621, +0.1115]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
