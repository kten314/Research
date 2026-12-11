# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.078 | 0.249 | 0.043 | 0.933 | 0.90 | 68/334 | 19.4 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (tta27s): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 163 | 0.02 | 0.02 |
| 0.1-0.2 | 47 | 0.14 | 0.26 |
| 0.2-0.3 | 31 | 0.24 | 0.13 |
| 0.3-0.4 | 25 | 0.35 | 0.28 |
| 0.4-0.5 | 11 | 0.44 | 0.45 |
| 0.5-0.6 | 5 | 0.54 | 0.60 |
| 0.6-0.7 | 4 | 0.67 | 1.00 |
| 0.7-0.8 | 3 | 0.74 | 1.00 |
| 0.8-0.9 | 1 | 0.87 | 1.00 |
| 0.9-1.0 | 44 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0288 [-0.0421, +0.0690]
- lineament_between_candidate_and_nearest_well: +0.0124 [-0.0157, +0.0625]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**tta27s minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0077 [-0.0341, +0.0472]
- lineament_between_candidate_and_nearest_well: +0.0134 [-0.0121, +0.0304]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
