# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.158 | 0.463 | 0.081 | 0.788 | 0.43 | 62/290 | 40.8 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19b): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 109 | 0.03 | 0.03 |
| 0.1-0.2 | 46 | 0.14 | 0.13 |
| 0.2-0.3 | 31 | 0.25 | 0.35 |
| 0.3-0.4 | 42 | 0.36 | 0.57 |
| 0.4-0.5 | 21 | 0.45 | 0.38 |
| 0.5-0.6 | 16 | 0.56 | 0.56 |
| 0.6-0.7 | 15 | 0.65 | 0.40 |
| 0.7-0.8 | 5 | 0.74 | 0.20 |
| 0.8-0.9 | 5 | 0.84 | 0.40 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0170 [-0.0149, +0.0594]
- lineament_between_candidate_and_nearest_well: -0.0516 [-0.0840, +0.0046]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**np19b minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0038 [-0.0230, +0.0168]
- lineament_between_candidate_and_nearest_well: -0.0078 [-0.0471, +0.0321]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
