# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.115 | 0.356 | 0.126 | 0.924 | 0.79 | 24/266 | 25.4 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (unetcwf): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 106 | 0.05 | 0.00 |
| 0.1-0.2 | 64 | 0.16 | 0.06 |
| 0.2-0.3 | 29 | 0.26 | 0.31 |
| 0.3-0.4 | 43 | 0.33 | 0.60 |
| 0.4-0.5 | 17 | 0.44 | 0.71 |
| 0.5-0.6 | 6 | 0.54 | 1.00 |
| 0.6-0.7 | 1 | 0.63 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0270 [-0.1505, +0.0342]
- lineament_between_candidate_and_nearest_well: -0.0304 [-0.0718, -0.0001] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**unetcwf minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0039 [-0.0714, +0.0831]
- lineament_between_candidate_and_nearest_well: +0.0135 [-0.0022, +0.0337]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
