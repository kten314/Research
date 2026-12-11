# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.050 | 0.156 | 0.059 | 0.990 | 0.95 | 55/290 | 11.0 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (tta27s): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 212 | 0.01 | 0.02 |
| 0.1-0.2 | 13 | 0.14 | 0.31 |
| 0.2-0.3 | 2 | 0.25 | 1.00 |
| 0.3-0.4 | 8 | 0.34 | 0.75 |
| 0.4-0.5 | 3 | 0.43 | 0.67 |
| 0.5-0.6 | 4 | 0.55 | 0.75 |
| 0.6-0.7 | 5 | 0.66 | 1.00 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 9 | 0.85 | 1.00 |
| 0.9-1.0 | 28 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0070 [-0.0143, +0.0307]
- lineament_between_candidate_and_nearest_well: -0.0475 [-0.1016, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**tta27s minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0138 [-0.0443, -0.0033] *
- lineament_between_candidate_and_nearest_well: -0.0037 [-0.0637, +0.0160]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
