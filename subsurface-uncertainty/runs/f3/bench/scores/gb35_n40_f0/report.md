# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.167 | 1.078 | 0.165 | 0.778 | 0.59 | 74/338 | 33.4 | gb35: hgb |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (gb35): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 239 | 0.00 | 0.14 |
| 0.1-0.2 | 20 | 0.16 | 0.05 |
| 0.2-0.3 | 5 | 0.24 | 0.00 |
| 0.4-0.5 | 10 | 0.47 | 0.50 |
| 0.5-0.6 | 12 | 0.54 | 0.25 |
| 0.6-0.7 | 3 | 0.64 | 0.33 |
| 0.8-0.9 | 2 | 0.85 | 0.00 |
| 0.9-1.0 | 47 | 0.99 | 0.72 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0760 [-0.1367, +0.0434]
- lineament_between_candidate_and_nearest_well: +0.0275 [+0.0085, +0.0396] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**gb35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0684 [-0.1228, +0.0750]
- lineament_between_candidate_and_nearest_well: +0.0126 [-0.0011, +0.0157]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
