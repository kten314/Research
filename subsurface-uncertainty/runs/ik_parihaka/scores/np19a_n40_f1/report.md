# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.181 | 0.597 | 0.144 | 0.721 | 0.55 | 5/290 | 39.0 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19a): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 195 | 0.05 | 0.14 |
| 0.1-0.2 | 60 | 0.14 | 0.32 |
| 0.2-0.3 | 24 | 0.24 | 0.58 |
| 0.3-0.4 | 6 | 0.35 | 0.67 |
| 0.4-0.5 | 4 | 0.45 | 1.00 |
| 0.5-0.6 | 1 | 0.51 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0263 [-0.0756, +0.1182]
- lineament_between_candidate_and_nearest_well: -0.1419 [-0.2153, -0.0026] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**np19a minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0104 [-0.0492, +0.0615]
- lineament_between_candidate_and_nearest_well: -0.0757 [-0.1145, -0.0023] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
