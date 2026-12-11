# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.192 | 0.574 | 0.123 | 0.755 | 0.50 | 137/302 | 39.0 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19b): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 70 | 0.03 | 0.06 |
| 0.1-0.2 | 35 | 0.15 | 0.09 |
| 0.2-0.3 | 31 | 0.24 | 0.19 |
| 0.3-0.4 | 29 | 0.36 | 0.14 |
| 0.4-0.5 | 24 | 0.45 | 0.46 |
| 0.5-0.6 | 26 | 0.55 | 0.54 |
| 0.6-0.7 | 36 | 0.65 | 0.36 |
| 0.7-0.8 | 24 | 0.74 | 0.58 |
| 0.8-0.9 | 18 | 0.86 | 0.39 |
| 0.9-1.0 | 9 | 0.94 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0122 [-0.0291, +0.0556]
- lineament_between_candidate_and_nearest_well: +0.0172 [+0.0019, +0.0410] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**np19b minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0504 [-0.0855, +0.2114]
- lineament_between_candidate_and_nearest_well: +0.0014 [-0.1169, +0.0638]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
