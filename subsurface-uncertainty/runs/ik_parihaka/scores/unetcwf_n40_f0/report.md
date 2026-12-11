# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.108 | 0.330 | 0.131 | 0.942 | 0.77 | 25/266 | 24.8 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (unetcwf): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 111 | 0.04 | 0.00 |
| 0.1-0.2 | 62 | 0.14 | 0.03 |
| 0.2-0.3 | 36 | 0.26 | 0.42 |
| 0.3-0.4 | 32 | 0.35 | 0.66 |
| 0.4-0.5 | 17 | 0.45 | 0.71 |
| 0.5-0.6 | 8 | 0.55 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0278 [-0.1058, +0.0028]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0518, +0.0011]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**unetcwf minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0185 [-0.0488, -0.0057] *
- lineament_between_candidate_and_nearest_well: -0.0157 [-0.0200, -0.0008] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
