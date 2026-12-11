# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.135 | 0.417 | 0.107 | 0.842 | 0.60 | 16/266 | 29.2 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (unetcwf): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 102 | 0.07 | 0.04 |
| 0.1-0.2 | 57 | 0.16 | 0.05 |
| 0.2-0.3 | 76 | 0.25 | 0.39 |
| 0.3-0.4 | 15 | 0.36 | 0.60 |
| 0.4-0.5 | 13 | 0.44 | 0.77 |
| 0.5-0.6 | 2 | 0.53 | 0.50 |
| 0.6-0.7 | 1 | 0.64 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0656 [-0.1589, +0.0123]
- lineament_between_candidate_and_nearest_well: -0.0670 [-0.0818, +0.0049]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**unetcwf minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0280 [+0.0003, +0.0538] *
- lineament_between_candidate_and_nearest_well: +0.0148 [-0.0050, +0.0182]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
