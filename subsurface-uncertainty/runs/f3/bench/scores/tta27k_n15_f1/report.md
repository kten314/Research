# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.135 | 0.394 | 0.094 | 0.871 | 0.67 | 133/334 | 36.4 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (tta27k): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 112 | 0.02 | 0.02 |
| 0.1-0.2 | 32 | 0.15 | 0.03 |
| 0.2-0.3 | 26 | 0.24 | 0.27 |
| 0.3-0.4 | 30 | 0.34 | 0.23 |
| 0.4-0.5 | 26 | 0.46 | 0.38 |
| 0.5-0.6 | 25 | 0.55 | 0.28 |
| 0.6-0.7 | 23 | 0.66 | 0.43 |
| 0.7-0.8 | 24 | 0.74 | 0.46 |
| 0.8-0.9 | 12 | 0.84 | 0.67 |
| 0.9-1.0 | 24 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0146 [-0.1148, +0.0532]
- lineament_between_candidate_and_nearest_well: +0.0198 [+0.0031, +0.0361] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**tta27k minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0179 [-0.1012, +0.0364]
- lineament_between_candidate_and_nearest_well: +0.0162 [-0.0010, +0.0304]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
