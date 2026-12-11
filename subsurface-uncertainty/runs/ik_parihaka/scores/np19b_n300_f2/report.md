# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.241 | 0.795 | 0.194 | 0.492 | 0.27 | 91/273 | 57.6 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19b): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 76 | 0.04 | 0.24 |
| 0.1-0.2 | 46 | 0.15 | 0.22 |
| 0.2-0.3 | 29 | 0.26 | 0.34 |
| 0.3-0.4 | 31 | 0.35 | 0.32 |
| 0.4-0.5 | 35 | 0.44 | 0.11 |
| 0.5-0.6 | 29 | 0.56 | 0.31 |
| 0.6-0.7 | 16 | 0.64 | 0.31 |
| 0.7-0.8 | 6 | 0.73 | 0.17 |
| 0.8-0.9 | 2 | 0.86 | 0.00 |
| 0.9-1.0 | 3 | 0.93 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0555 [+0.0131, +0.0934] *
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0395, +0.0336]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**np19b minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0346 [+0.0104, +0.0665] *
- lineament_between_candidate_and_nearest_well: +0.0156 [-0.0018, +0.0335]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
