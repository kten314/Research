# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.199 | 0.597 | 0.138 | 0.688 | 0.41 | 82/290 | 44.8 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19c): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 105 | 0.04 | 0.10 |
| 0.1-0.2 | 40 | 0.15 | 0.25 |
| 0.2-0.3 | 38 | 0.25 | 0.32 |
| 0.3-0.4 | 25 | 0.34 | 0.28 |
| 0.4-0.5 | 22 | 0.45 | 0.27 |
| 0.5-0.6 | 7 | 0.55 | 0.29 |
| 0.6-0.7 | 13 | 0.66 | 0.38 |
| 0.7-0.8 | 22 | 0.75 | 0.41 |
| 0.8-0.9 | 14 | 0.86 | 0.36 |
| 0.9-1.0 | 4 | 0.93 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0216 [-0.0398, +0.0877]
- lineament_between_candidate_and_nearest_well: -0.0679 [-0.1223, +0.0268]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**np19c minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0057 [-0.0338, +0.0449]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0281, +0.0271]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
