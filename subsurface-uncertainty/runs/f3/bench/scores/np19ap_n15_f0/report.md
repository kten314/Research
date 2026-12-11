# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.166 | 0.522 | 0.062 | 0.678 | 0.43 | 12/338 | 45.6 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19ap): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 96 | 0.07 | 0.14 |
| 0.1-0.2 | 126 | 0.14 | 0.18 |
| 0.2-0.3 | 67 | 0.25 | 0.24 |
| 0.3-0.4 | 37 | 0.34 | 0.54 |
| 0.4-0.5 | 10 | 0.44 | 0.50 |
| 0.5-0.6 | 1 | 0.60 | 1.00 |
| 0.6-0.7 | 1 | 0.69 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0421 [-0.1313, +0.0109]
- lineament_between_candidate_and_nearest_well: +0.0088 [-0.0014, +0.0316]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**np19ap minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0276 [-0.0785, +0.0019]
- lineament_between_candidate_and_nearest_well: +0.0081 [+0.0009, +0.0217] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
