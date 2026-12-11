# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.184 | 0.584 | 0.129 | 0.668 | 0.41 | 2/338 | 46.6 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19a): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 215 | 0.06 | 0.15 |
| 0.1-0.2 | 95 | 0.14 | 0.32 |
| 0.2-0.3 | 19 | 0.25 | 0.58 |
| 0.3-0.4 | 7 | 0.35 | 0.43 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0309 [-0.1858, -0.0004] *
- lineament_between_candidate_and_nearest_well: +0.0479 [+0.0155, +0.0725] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**np19a minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0233 [-0.1072, -0.0010] *
- lineament_between_candidate_and_nearest_well: +0.0330 [+0.0091, +0.0503] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
