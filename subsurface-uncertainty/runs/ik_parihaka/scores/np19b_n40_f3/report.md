# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.194 | 0.585 | 0.139 | 0.753 | 0.53 | 141/302 | 40.6 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19b): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 61 | 0.04 | 0.07 |
| 0.1-0.2 | 35 | 0.15 | 0.09 |
| 0.2-0.3 | 36 | 0.24 | 0.17 |
| 0.3-0.4 | 29 | 0.36 | 0.14 |
| 0.4-0.5 | 23 | 0.45 | 0.35 |
| 0.5-0.6 | 30 | 0.55 | 0.57 |
| 0.6-0.7 | 36 | 0.65 | 0.33 |
| 0.7-0.8 | 25 | 0.75 | 0.60 |
| 0.8-0.9 | 17 | 0.86 | 0.41 |
| 0.9-1.0 | 10 | 0.94 | 0.60 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0088 [-0.0519, +0.0399]
- lineament_between_candidate_and_nearest_well: +0.0047 [-0.0358, +0.0277]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**np19b minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0061 [-0.0652, +0.0732]
- lineament_between_candidate_and_nearest_well: +0.0572 [+0.0140, +0.0977] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
