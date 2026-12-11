# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.138 | 0.402 | 0.089 | 0.871 | 0.67 | 131/334 | 36.6 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (tta27s): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 128 | 0.01 | 0.02 |
| 0.1-0.2 | 35 | 0.15 | 0.20 |
| 0.2-0.3 | 23 | 0.25 | 0.17 |
| 0.3-0.4 | 17 | 0.34 | 0.35 |
| 0.4-0.5 | 25 | 0.45 | 0.32 |
| 0.5-0.6 | 15 | 0.54 | 0.27 |
| 0.6-0.7 | 21 | 0.65 | 0.43 |
| 0.7-0.8 | 23 | 0.75 | 0.43 |
| 0.8-0.9 | 18 | 0.84 | 0.50 |
| 0.9-1.0 | 29 | 0.97 | 0.97 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.1311, +0.0535]
- lineament_between_candidate_and_nearest_well: +0.0220 [+0.0041, +0.0377] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**tta27s minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0245 [-0.1175, +0.0367]
- lineament_between_candidate_and_nearest_well: +0.0184 [+0.0001, +0.0333] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
