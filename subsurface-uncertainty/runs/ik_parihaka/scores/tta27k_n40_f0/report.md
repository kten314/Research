# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.024 | 0.117 | 0.062 | 0.984 | 0.91 | 63/266 | 2.0 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (tta27k): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 166 | 0.03 | 0.00 |
| 0.1-0.2 | 30 | 0.14 | 0.00 |
| 0.2-0.3 | 7 | 0.24 | 0.00 |
| 0.7-0.8 | 2 | 0.77 | 1.00 |
| 0.8-0.9 | 31 | 0.86 | 0.97 |
| 0.9-1.0 | 30 | 0.93 | 0.87 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0118 [-0.0030, +0.0756]
- lineament_between_candidate_and_nearest_well: -0.0113 [-0.0160, +0.0038]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**tta27k minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0210 [-0.0086, +0.1120]
- lineament_between_candidate_and_nearest_well: +0.0123 [-0.0043, +0.0190]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
