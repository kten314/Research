# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.119 | 0.384 | 0.090 | 0.877 | 0.79 | 48/290 | 22.2 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (unetcwf): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 78 | 0.05 | 0.04 |
| 0.1-0.2 | 92 | 0.15 | 0.09 |
| 0.2-0.3 | 48 | 0.26 | 0.19 |
| 0.3-0.4 | 24 | 0.37 | 0.46 |
| 0.4-0.5 | 23 | 0.47 | 0.70 |
| 0.5-0.6 | 13 | 0.56 | 0.92 |
| 0.6-0.7 | 11 | 0.64 | 0.91 |
| 0.7-0.8 | 1 | 0.76 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0223 [-0.0070, +0.0618]
- lineament_between_candidate_and_nearest_well: -0.0590 [-0.1114, -0.0049] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**unetcwf minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0073, +0.0088]
- lineament_between_candidate_and_nearest_well: -0.0152 [-0.0360, +0.0004]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
