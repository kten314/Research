# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.207 | 0.707 | 0.187 | 0.729 | 0.59 | 0/290 | 42.0 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19a): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 256 | 0.04 | 0.19 |
| 0.1-0.2 | 32 | 0.13 | 0.62 |
| 0.2-0.3 | 2 | 0.25 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0037 [-0.0634, +0.0559]
- lineament_between_candidate_and_nearest_well: -0.0821 [-0.1916, +0.0221]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**np19a minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0245 [-0.0653, +0.0011]
- lineament_between_candidate_and_nearest_well: -0.0383 [-0.0872, +0.0115]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
