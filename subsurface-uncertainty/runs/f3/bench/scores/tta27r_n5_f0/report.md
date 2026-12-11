# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.158 | 0.487 | 0.100 | 0.804 | 0.57 | 45/338 | 40.8 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (tta27r): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 79 | 0.16 | 0.00 |
| 0.2-0.3 | 68 | 0.26 | 0.12 |
| 0.3-0.4 | 146 | 0.35 | 0.32 |
| 0.4-0.5 | 45 | 0.42 | 0.53 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0078 [-0.0367, +0.0589]
- lineament_between_candidate_and_nearest_well: +0.0109 [-0.0140, +0.0497]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**tta27r minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0312 [-0.0079, +0.0537]
- lineament_between_candidate_and_nearest_well: -0.0437 [-0.0717, -0.0066] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
