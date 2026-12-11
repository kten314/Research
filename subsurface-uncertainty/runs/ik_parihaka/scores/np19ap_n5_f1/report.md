# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.192 | 0.609 | 0.135 | 0.631 | 0.36 | 4/290 | 40.6 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19ap): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 168 | 0.06 | 0.16 |
| 0.1-0.2 | 98 | 0.13 | 0.32 |
| 0.2-0.3 | 13 | 0.23 | 0.46 |
| 0.3-0.4 | 7 | 0.35 | 0.43 |
| 0.4-0.5 | 3 | 0.45 | 0.67 |
| 0.5-0.6 | 1 | 0.52 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0737 [-0.1631, +0.0312]
- lineament_between_candidate_and_nearest_well: +0.0168 [+0.0004, +0.0462] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**np19ap minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0124 [-0.0310, +0.0151]
- lineament_between_candidate_and_nearest_well: +0.0040 [+0.0004, +0.0097] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
