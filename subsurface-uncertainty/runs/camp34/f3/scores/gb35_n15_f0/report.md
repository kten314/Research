# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.203 | 1.045 | 0.196 | 0.707 | 0.46 | 41/338 | 40.2 | gb35: hgb |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.201 | 0.594 | 0.226 | 0.773 | 0.59 | 20/338 | 35.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (gb35): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 280 | 0.01 | 0.18 |
| 0.1-0.2 | 15 | 0.16 | 0.13 |
| 0.2-0.3 | 1 | 0.22 | 1.00 |
| 0.3-0.4 | 1 | 0.37 | 1.00 |
| 0.4-0.5 | 1 | 0.43 | 1.00 |
| 0.5-0.6 | 1 | 0.52 | 0.00 |
| 0.6-0.7 | 2 | 0.65 | 1.00 |
| 0.7-0.8 | 6 | 0.74 | 0.67 |
| 0.8-0.9 | 12 | 0.86 | 0.50 |
| 0.9-1.0 | 19 | 0.98 | 0.53 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1037 [-0.0718, +0.3014]
- lineament_between_candidate_and_nearest_well: +0.0051 [-0.0399, +0.0800]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0392 [+0.0101, +0.0834] *
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0072, +0.0153]

**gb35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0645 [-0.0979, +0.2180]
- lineament_between_candidate_and_nearest_well: +0.0034 [-0.0327, +0.0704]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
