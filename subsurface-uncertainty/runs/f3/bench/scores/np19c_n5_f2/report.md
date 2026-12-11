# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.277 | 0.887 | 0.262 | 0.540 | 0.20 | 81/348 | 67.2 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (np19c): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 169 | 0.03 | 0.23 |
| 0.1-0.2 | 54 | 0.15 | 0.43 |
| 0.2-0.3 | 22 | 0.25 | 0.18 |
| 0.3-0.4 | 22 | 0.35 | 0.18 |
| 0.4-0.5 | 14 | 0.44 | 0.29 |
| 0.5-0.6 | 15 | 0.55 | 0.27 |
| 0.6-0.7 | 10 | 0.66 | 0.50 |
| 0.7-0.8 | 16 | 0.74 | 0.25 |
| 0.8-0.9 | 20 | 0.86 | 0.00 |
| 0.9-1.0 | 6 | 0.94 | 0.17 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0635 [-0.1514, +0.1881]
- lineament_between_candidate_and_nearest_well: -0.0308 [-0.0378, +0.0104]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**np19c minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0564 [-0.0315, +0.1978]
- lineament_between_candidate_and_nearest_well: -0.0320 [-0.0362, +0.0073]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
