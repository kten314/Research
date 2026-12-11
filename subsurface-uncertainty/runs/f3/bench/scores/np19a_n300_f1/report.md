# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.213 | 0.677 | 0.175 | 0.650 | 0.42 | 4/334 | 53.8 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (np19a): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 223 | 0.06 | 0.21 |
| 0.1-0.2 | 79 | 0.14 | 0.34 |
| 0.2-0.3 | 22 | 0.24 | 0.50 |
| 0.3-0.4 | 6 | 0.33 | 0.50 |
| 0.4-0.5 | 3 | 0.43 | 0.00 |
| 0.6-0.7 | 1 | 0.63 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0175 [-0.1032, +0.0796]
- lineament_between_candidate_and_nearest_well: +0.0064 [-0.0146, +0.0840]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**np19a minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0036 [-0.0594, +0.0309]
- lineament_between_candidate_and_nearest_well: +0.0074 [+0.0017, +0.0353] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
