# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.199 | 0.705 | 0.171 | 0.679 | 0.32 | 28/338 | 50.0 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19c): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 221 | 0.02 | 0.17 |
| 0.1-0.2 | 51 | 0.14 | 0.35 |
| 0.2-0.3 | 25 | 0.24 | 0.40 |
| 0.3-0.4 | 13 | 0.35 | 0.31 |
| 0.4-0.5 | 10 | 0.45 | 0.30 |
| 0.5-0.6 | 4 | 0.54 | 0.25 |
| 0.6-0.7 | 6 | 0.68 | 0.17 |
| 0.7-0.8 | 4 | 0.77 | 0.50 |
| 0.8-0.9 | 3 | 0.85 | 0.00 |
| 0.9-1.0 | 1 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0386 [-0.1221, +0.1165]
- lineament_between_candidate_and_nearest_well: +0.0596 [+0.0021, +0.1394] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**np19c minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0003 [-0.0289, +0.0498]
- lineament_between_candidate_and_nearest_well: +0.0050 [-0.0056, +0.0186]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
