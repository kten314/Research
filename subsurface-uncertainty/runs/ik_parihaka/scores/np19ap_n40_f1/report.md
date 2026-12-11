# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.199 | 0.643 | 0.151 | 0.623 | 0.36 | 2/290 | 41.8 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19ap): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 187 | 0.05 | 0.19 |
| 0.1-0.2 | 80 | 0.13 | 0.34 |
| 0.2-0.3 | 14 | 0.25 | 0.21 |
| 0.3-0.4 | 7 | 0.33 | 0.57 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0047 [-0.0885, +0.0829]
- lineament_between_candidate_and_nearest_well: -0.1612 [-0.2419, -0.0109] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**np19ap minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0112 [-0.0663, +0.0241]
- lineament_between_candidate_and_nearest_well: -0.0950 [-0.1410, -0.0106] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
