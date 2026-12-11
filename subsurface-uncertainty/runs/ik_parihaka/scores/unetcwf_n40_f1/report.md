# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.108 | 0.360 | 0.101 | 0.899 | 0.83 | 58/290 | 17.2 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (unetcwf): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 88 | 0.06 | 0.03 |
| 0.1-0.2 | 92 | 0.16 | 0.07 |
| 0.2-0.3 | 28 | 0.25 | 0.21 |
| 0.3-0.4 | 24 | 0.33 | 0.29 |
| 0.4-0.5 | 17 | 0.43 | 0.59 |
| 0.5-0.6 | 26 | 0.54 | 0.92 |
| 0.6-0.7 | 11 | 0.65 | 0.91 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0151 [-0.0374, +0.0522]
- lineament_between_candidate_and_nearest_well: -0.0872 [-0.1190, -0.0050] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**unetcwf minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0008 [-0.0110, +0.0064]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0348, -0.0046] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
