# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.037 | 0.139 | 0.052 | 0.986 | 1.00 | 94/348 | 9.4 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (tta27r): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 211 | 0.02 | 0.01 |
| 0.1-0.2 | 25 | 0.14 | 0.08 |
| 0.2-0.3 | 9 | 0.25 | 0.22 |
| 0.3-0.4 | 9 | 0.35 | 0.00 |
| 0.4-0.5 | 7 | 0.43 | 0.00 |
| 0.5-0.6 | 5 | 0.57 | 0.20 |
| 0.6-0.7 | 5 | 0.65 | 1.00 |
| 0.7-0.8 | 11 | 0.76 | 0.82 |
| 0.8-0.9 | 18 | 0.86 | 1.00 |
| 0.9-1.0 | 48 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0029 [-0.0361, +0.0178]
- lineament_between_candidate_and_nearest_well: +0.0032 [-0.0059, +0.0209]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**tta27r minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0633 [-0.0151, +0.0898]
- lineament_between_candidate_and_nearest_well: +0.0614 [-0.0081, +0.1043]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
