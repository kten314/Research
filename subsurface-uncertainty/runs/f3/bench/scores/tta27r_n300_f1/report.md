# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.080 | 0.250 | 0.044 | 0.936 | 0.87 | 81/334 | 22.6 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (tta27r): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 159 | 0.02 | 0.02 |
| 0.1-0.2 | 35 | 0.15 | 0.23 |
| 0.2-0.3 | 33 | 0.25 | 0.12 |
| 0.3-0.4 | 26 | 0.34 | 0.38 |
| 0.4-0.5 | 21 | 0.44 | 0.29 |
| 0.5-0.6 | 9 | 0.55 | 0.56 |
| 0.6-0.7 | 5 | 0.67 | 1.00 |
| 0.7-0.8 | 1 | 0.77 | 1.00 |
| 0.8-0.9 | 5 | 0.86 | 1.00 |
| 0.9-1.0 | 40 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0292 [-0.0312, +0.0606]
- lineament_between_candidate_and_nearest_well: +0.0136 [-0.0145, +0.0638]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**tta27r minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0081 [-0.0332, +0.0443]
- lineament_between_candidate_and_nearest_well: +0.0147 [-0.0110, +0.0324]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
