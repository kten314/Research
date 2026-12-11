# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.149 | 0.459 | 0.129 | 0.845 | 0.56 | 133/273 | 31.4 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (unetcwf): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 39 | 0.06 | 0.03 |
| 0.1-0.2 | 45 | 0.13 | 0.02 |
| 0.2-0.3 | 33 | 0.23 | 0.06 |
| 0.3-0.4 | 23 | 0.32 | 0.04 |
| 0.4-0.5 | 29 | 0.43 | 0.28 |
| 0.5-0.6 | 39 | 0.55 | 0.41 |
| 0.6-0.7 | 36 | 0.64 | 0.56 |
| 0.7-0.8 | 28 | 0.73 | 0.61 |
| 0.8-0.9 | 1 | 0.85 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0308 [-0.0028, +0.0472]
- lineament_between_candidate_and_nearest_well: -0.0187 [-0.0353, -0.0003] *

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**unetcwf minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0099 [-0.0179, +0.0464]
- lineament_between_candidate_and_nearest_well: +0.0180 [-0.0034, +0.0299]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
