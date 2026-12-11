# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.175 | 0.542 | 0.075 | 0.651 | 0.40 | 2/338 | 46.6 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19ap): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 111 | 0.06 | 0.14 |
| 0.1-0.2 | 130 | 0.14 | 0.19 |
| 0.2-0.3 | 66 | 0.24 | 0.39 |
| 0.3-0.4 | 29 | 0.34 | 0.38 |
| 0.4-0.5 | 2 | 0.46 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0384 [-0.0947, +0.0736]
- lineament_between_candidate_and_nearest_well: +0.0518 [-0.0009, +0.1233]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**np19ap minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0005 [-0.0080, +0.0078]
- lineament_between_candidate_and_nearest_well: -0.0028 [-0.0081, +0.0091]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
