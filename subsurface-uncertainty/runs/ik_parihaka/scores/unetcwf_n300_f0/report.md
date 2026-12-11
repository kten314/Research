# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.111 | 0.336 | 0.125 | 0.933 | 0.77 | 26/266 | 25.2 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (unetcwf): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 116 | 0.04 | 0.00 |
| 0.1-0.2 | 53 | 0.13 | 0.04 |
| 0.2-0.3 | 37 | 0.25 | 0.41 |
| 0.3-0.4 | 34 | 0.34 | 0.62 |
| 0.4-0.5 | 16 | 0.43 | 0.69 |
| 0.5-0.6 | 10 | 0.54 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0127 [-0.0234, +0.0709]
- lineament_between_candidate_and_nearest_well: -0.0314 [-0.0523, +0.0045]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**unetcwf minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0107 [-0.0369, +0.0043]
- lineament_between_candidate_and_nearest_well: +0.0080 [+0.0007, +0.0180] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
