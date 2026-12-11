# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.154 | 0.471 | 0.076 | 0.752 | 0.43 | 74/266 | 34.4 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19b): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 72 | 0.04 | 0.06 |
| 0.1-0.2 | 64 | 0.15 | 0.12 |
| 0.2-0.3 | 36 | 0.24 | 0.17 |
| 0.3-0.4 | 20 | 0.35 | 0.50 |
| 0.4-0.5 | 30 | 0.44 | 0.33 |
| 0.5-0.6 | 19 | 0.57 | 0.32 |
| 0.6-0.7 | 15 | 0.64 | 0.53 |
| 0.7-0.8 | 5 | 0.75 | 0.60 |
| 0.8-0.9 | 4 | 0.85 | 0.75 |
| 0.9-1.0 | 1 | 0.90 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0316 [-0.1260, +0.0131]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0024, +0.0307]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**np19b minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0086 [-0.0924, +0.1024]
- lineament_between_candidate_and_nearest_well: +0.0550 [-0.0022, +0.1158]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
