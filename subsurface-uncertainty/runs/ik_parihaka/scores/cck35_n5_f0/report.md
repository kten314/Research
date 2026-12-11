# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.152 | 1.435 | 0.161 | 0.900 | 0.75 | 104/266 | 22.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (cck35): Brier 0.0656, ECE 0.0692, reservoir fraction 0.035.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 127 | 0.01 | 0.01 |
| 0.1-0.2 | 15 | 0.15 | 0.00 |
| 0.2-0.3 | 9 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.33 | 0.27 |
| 0.4-0.5 | 5 | 0.44 | 0.00 |
| 0.5-0.6 | 8 | 0.52 | 0.25 |
| 0.6-0.7 | 7 | 0.63 | 0.14 |
| 0.7-0.8 | 3 | 0.75 | 0.00 |
| 0.8-0.9 | 12 | 0.83 | 0.67 |
| 0.9-1.0 | 69 | 0.99 | 0.62 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0042 [-0.1491, +0.0912]
- lineament_between_candidate_and_nearest_well: +0.0319 [+0.0115, +0.0520] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**cck35 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0978 [-0.1503, +0.2778]
- lineament_between_candidate_and_nearest_well: +0.1138 [+0.0155, +0.1520] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
