# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.183 | 0.558 | 0.080 | 0.645 | 0.40 | 38/348 | 52.0 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (np19a): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 93 | 0.06 | 0.13 |
| 0.1-0.2 | 111 | 0.14 | 0.27 |
| 0.2-0.3 | 66 | 0.24 | 0.26 |
| 0.3-0.4 | 40 | 0.34 | 0.33 |
| 0.4-0.5 | 22 | 0.46 | 0.27 |
| 0.5-0.6 | 11 | 0.54 | 0.55 |
| 0.6-0.7 | 3 | 0.67 | 1.00 |
| 0.7-0.8 | 1 | 0.72 | 0.00 |
| 0.8-0.9 | 1 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0255 [-0.0260, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0442 [-0.0528, +0.0371]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**np19a minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0102 [-0.0222, +0.0451]
- lineament_between_candidate_and_nearest_well: -0.0230 [-0.0261, +0.0299]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
