# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.164 | 0.499 | 0.046 | 0.693 | 0.38 | 8/338 | 45.0 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (tta27k): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 25 | 0.07 | 0.00 |
| 0.1-0.2 | 123 | 0.15 | 0.13 |
| 0.2-0.3 | 147 | 0.25 | 0.29 |
| 0.3-0.4 | 35 | 0.34 | 0.40 |
| 0.4-0.5 | 8 | 0.42 | 0.62 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0269 [-0.0750, +0.0760]
- lineament_between_candidate_and_nearest_well: +0.0334 [-0.0012, +0.0899]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**tta27k minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0120 [+0.0043, +0.0175] *
- lineament_between_candidate_and_nearest_well: -0.0213 [-0.0331, -0.0059] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
