# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_map | 0.141 | 0.428 | 0.093 | 0.839 | 0.56 | 36/273 | 30.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_map): Brier 0.0459, ECE 0.0540, reservoir fraction 0.035.

Reliability (ik_map):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 51 | 0.05 | 0.00 |
| 0.1-0.2 | 75 | 0.14 | 0.03 |
| 0.2-0.3 | 52 | 0.25 | 0.37 |
| 0.3-0.4 | 59 | 0.33 | 0.37 |
| 0.4-0.5 | 14 | 0.44 | 0.57 |
| 0.5-0.6 | 17 | 0.53 | 0.71 |
| 0.6-0.7 | 5 | 0.64 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_map** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0446 [+0.0116, +0.0583] *
- lineament_between_candidate_and_nearest_well: -0.0286 [-0.0436, -0.0058] *

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**ik_map minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0238 [+0.0045, +0.0338] *
- lineament_between_candidate_and_nearest_well: +0.0081 [-0.0059, +0.0135]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
