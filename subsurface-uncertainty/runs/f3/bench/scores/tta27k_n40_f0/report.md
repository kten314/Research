# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.176 | 0.480 | 0.204 | 0.843 | 0.75 | 155/338 | 50.8 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (tta27k): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 116 | 0.01 | 0.02 |
| 0.1-0.2 | 17 | 0.14 | 0.47 |
| 0.2-0.3 | 25 | 0.26 | 0.28 |
| 0.3-0.4 | 25 | 0.34 | 0.12 |
| 0.4-0.5 | 13 | 0.45 | 0.23 |
| 0.5-0.6 | 9 | 0.57 | 0.11 |
| 0.6-0.7 | 64 | 0.65 | 0.05 |
| 0.7-0.8 | 19 | 0.74 | 0.26 |
| 0.8-0.9 | 16 | 0.84 | 0.75 |
| 0.9-1.0 | 34 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0482 [-0.0109, +0.1712]
- lineament_between_candidate_and_nearest_well: +0.0114 [-0.0270, +0.0222]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**tta27k minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0558 [+0.0028, +0.2498] *
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0415, +0.0078]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
