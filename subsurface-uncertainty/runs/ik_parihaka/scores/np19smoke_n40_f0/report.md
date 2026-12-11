# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19smoke | 0.207 | 0.818 | 0.201 | 0.970 | 0.85 | 0/266 | 34.8 | np19smoke: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19smoke): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19smoke):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 266 | 0.02 | 0.22 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19smoke** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0715 [-0.2676, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0870 [-0.1164, -0.0000] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**np19smoke minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0622 [-0.2086, -0.0030] *
- lineament_between_candidate_and_nearest_well: -0.0634 [-0.0845, -0.0015] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
