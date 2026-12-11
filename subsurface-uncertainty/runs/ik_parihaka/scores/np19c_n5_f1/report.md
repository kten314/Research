# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.208 | 0.629 | 0.155 | 0.641 | 0.34 | 64/290 | 45.6 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19c): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 120 | 0.04 | 0.12 |
| 0.1-0.2 | 50 | 0.15 | 0.40 |
| 0.2-0.3 | 39 | 0.24 | 0.18 |
| 0.3-0.4 | 17 | 0.34 | 0.35 |
| 0.4-0.5 | 16 | 0.45 | 0.19 |
| 0.5-0.6 | 17 | 0.54 | 0.59 |
| 0.6-0.7 | 9 | 0.65 | 0.22 |
| 0.7-0.8 | 10 | 0.74 | 0.40 |
| 0.8-0.9 | 11 | 0.85 | 0.27 |
| 0.9-1.0 | 1 | 0.92 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0020 [-0.0517, +0.0904]
- lineament_between_candidate_and_nearest_well: -0.0088 [-0.0753, +0.0344]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**np19c minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0634 [+0.0037, +0.0935] *
- lineament_between_candidate_and_nearest_well: -0.0216 [-0.0753, +0.0056]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
