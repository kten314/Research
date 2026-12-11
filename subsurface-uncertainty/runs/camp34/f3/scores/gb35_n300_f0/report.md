# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.113 | 0.440 | 0.113 | 0.906 | 0.79 | 98/338 | 25.0 | gb35: hgb |
| prior | 0.290 | 0.774 | 0.336 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.260 | 0.713 | 0.374 | 0.814 | 0.79 | 337/338 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (gb35): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 211 | 0.01 | 0.06 |
| 0.1-0.2 | 9 | 0.14 | 0.00 |
| 0.2-0.3 | 9 | 0.24 | 0.00 |
| 0.3-0.4 | 11 | 0.34 | 0.36 |
| 0.4-0.5 | 8 | 0.44 | 0.25 |
| 0.5-0.6 | 6 | 0.56 | 0.33 |
| 0.6-0.7 | 8 | 0.66 | 0.12 |
| 0.7-0.8 | 8 | 0.75 | 0.25 |
| 0.8-0.9 | 7 | 0.86 | 0.43 |
| 0.9-1.0 | 61 | 0.98 | 0.84 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0117 [-0.0644, +0.0623]
- lineament_between_candidate_and_nearest_well: +0.0160 [-0.0378, +0.0664]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0407 [+0.0253, +0.0516] *
- lineament_between_candidate_and_nearest_well: -0.0003 [-0.0108, +0.0014]

**gb35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.0923, +0.0155]
- lineament_between_candidate_and_nearest_well: +0.0163 [-0.0349, +0.0673]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
