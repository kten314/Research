# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.139 | 0.514 | 0.134 | 0.894 | 0.70 | 10/266 | 29.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.436 | 1.101 | 0.515 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.431 | 1.090 | 0.511 | 0.440 | 0.13 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (cck35): Brier 0.0511, ECE 0.0543, reservoir fraction 0.035.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 181 | 0.01 | 0.04 |
| 0.1-0.2 | 42 | 0.15 | 0.52 |
| 0.2-0.3 | 22 | 0.25 | 0.55 |
| 0.3-0.4 | 11 | 0.32 | 0.73 |
| 0.4-0.5 | 4 | 0.44 | 0.75 |
| 0.5-0.6 | 5 | 0.53 | 1.00 |
| 0.6-0.7 | 1 | 0.69 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0010 [-0.2426, +0.1414]
- lineament_between_candidate_and_nearest_well: -0.1318 [-0.1568, +0.0032]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0785, +0.2195]
- lineament_between_candidate_and_nearest_well: +0.0841 [-0.0001, +0.0990]

**cck35 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0201 [-0.4621, +0.2199]
- lineament_between_candidate_and_nearest_well: -0.2159 [-0.2558, +0.0034]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
