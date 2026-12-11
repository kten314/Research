# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.192 | 0.591 | 0.112 | 0.645 | 0.48 | 6/334 | 50.6 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (np19apu): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 106 | 0.07 | 0.15 |
| 0.1-0.2 | 148 | 0.14 | 0.22 |
| 0.2-0.3 | 57 | 0.24 | 0.42 |
| 0.3-0.4 | 17 | 0.33 | 0.59 |
| 0.4-0.5 | 4 | 0.42 | 0.75 |
| 0.5-0.6 | 1 | 0.58 | 0.00 |
| 0.6-0.7 | 1 | 0.63 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0260 [-0.0744, +0.0772]
- lineament_between_candidate_and_nearest_well: -0.0024 [-0.0290, +0.0739]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**np19apu minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0049 [-0.0287, +0.0231]
- lineament_between_candidate_and_nearest_well: -0.0014 [-0.0135, +0.0252]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
