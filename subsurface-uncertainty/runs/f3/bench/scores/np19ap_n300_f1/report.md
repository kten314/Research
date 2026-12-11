# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.218 | 0.715 | 0.165 | 0.532 | 0.34 | 3/334 | 53.4 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (np19ap): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 180 | 0.06 | 0.24 |
| 0.1-0.2 | 116 | 0.14 | 0.26 |
| 0.2-0.3 | 30 | 0.24 | 0.43 |
| 0.3-0.4 | 5 | 0.34 | 0.20 |
| 0.4-0.5 | 3 | 0.42 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0063 [-0.1203, +0.0712]
- lineament_between_candidate_and_nearest_well: +0.0077 [-0.0142, +0.0831]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**np19ap minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0148 [-0.0784, +0.0203]
- lineament_between_candidate_and_nearest_well: +0.0088 [+0.0019, +0.0344] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
