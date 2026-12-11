# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.082 | 0.289 | 0.134 | 0.943 | 0.96 | 121/348 | 20.2 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (tta27k): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 74 | 0.06 | 0.05 |
| 0.1-0.2 | 84 | 0.14 | 0.01 |
| 0.2-0.3 | 43 | 0.23 | 0.02 |
| 0.3-0.4 | 26 | 0.35 | 0.04 |
| 0.4-0.5 | 17 | 0.46 | 0.12 |
| 0.5-0.6 | 19 | 0.55 | 0.32 |
| 0.6-0.7 | 19 | 0.66 | 0.53 |
| 0.7-0.8 | 7 | 0.75 | 0.57 |
| 0.8-0.9 | 15 | 0.87 | 1.00 |
| 0.9-1.0 | 44 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0458 [-0.0141, +0.0802]
- lineament_between_candidate_and_nearest_well: +0.0120 [-0.0010, +0.0280]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**tta27k minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0306 [-0.0243, +0.0829]
- lineament_between_candidate_and_nearest_well: +0.0332 [+0.0012, +0.0473] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
