# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.210 | 0.647 | 0.133 | 0.550 | 0.31 | 16/334 | 57.6 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (np19ap): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 108 | 0.06 | 0.21 |
| 0.1-0.2 | 123 | 0.15 | 0.27 |
| 0.2-0.3 | 63 | 0.24 | 0.29 |
| 0.3-0.4 | 24 | 0.34 | 0.50 |
| 0.4-0.5 | 10 | 0.44 | 0.10 |
| 0.5-0.6 | 5 | 0.54 | 0.00 |
| 0.7-0.8 | 1 | 0.78 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0041 [-0.1195, +0.1061]
- lineament_between_candidate_and_nearest_well: +0.0285 [+0.0096, +0.0585] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**np19ap minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.1058, +0.0894]
- lineament_between_candidate_and_nearest_well: +0.0249 [-0.0111, +0.0527]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
