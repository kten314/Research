# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.116 | 0.376 | 0.073 | 0.865 | 0.62 | 66/266 | 18.2 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19c): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 134 | 0.03 | 0.04 |
| 0.1-0.2 | 30 | 0.13 | 0.07 |
| 0.2-0.3 | 18 | 0.26 | 0.17 |
| 0.3-0.4 | 18 | 0.35 | 0.22 |
| 0.4-0.5 | 11 | 0.46 | 0.73 |
| 0.5-0.6 | 12 | 0.55 | 0.58 |
| 0.6-0.7 | 9 | 0.66 | 0.78 |
| 0.7-0.8 | 8 | 0.74 | 0.50 |
| 0.8-0.9 | 20 | 0.85 | 0.65 |
| 0.9-1.0 | 6 | 0.93 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0162 [-0.0061, +0.0597]
- lineament_between_candidate_and_nearest_well: -0.0264 [-0.0380, +0.0181]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**np19c minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0255 [-0.0088, +0.0961]
- lineament_between_candidate_and_nearest_well: -0.0027 [-0.0127, +0.0135]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
