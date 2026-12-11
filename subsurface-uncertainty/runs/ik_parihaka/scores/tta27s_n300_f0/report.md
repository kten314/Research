# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.041 | 0.164 | 0.103 | 0.990 | 0.92 | 68/266 | 4.0 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (tta27s): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 157 | 0.03 | 0.00 |
| 0.1-0.2 | 19 | 0.15 | 0.00 |
| 0.2-0.3 | 11 | 0.23 | 0.00 |
| 0.3-0.4 | 11 | 0.34 | 0.00 |
| 0.4-0.5 | 4 | 0.46 | 0.00 |
| 0.5-0.6 | 3 | 0.55 | 0.67 |
| 0.6-0.7 | 12 | 0.66 | 0.83 |
| 0.7-0.8 | 46 | 0.74 | 0.93 |
| 0.8-0.9 | 3 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0004 [-0.0084, +0.0154]
- lineament_between_candidate_and_nearest_well: -0.0088 [-0.0130, +0.0008]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**tta27s minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0230 [-0.0770, +0.0044]
- lineament_between_candidate_and_nearest_well: +0.0306 [-0.0021, +0.0502]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
