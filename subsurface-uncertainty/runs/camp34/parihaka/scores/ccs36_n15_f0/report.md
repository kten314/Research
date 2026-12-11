# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.115 | 0.320 | 0.124 | 0.962 | 0.92 | 9/266 | 30.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.436 | 1.101 | 0.515 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.431 | 1.090 | 0.511 | 0.440 | 0.13 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs36): Brier 0.0472, ECE 0.0503, reservoir fraction 0.035.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 137 | 0.01 | 0.00 |
| 0.1-0.2 | 65 | 0.17 | 0.12 |
| 0.2-0.3 | 25 | 0.25 | 0.56 |
| 0.3-0.4 | 30 | 0.34 | 0.93 |
| 0.4-0.5 | 7 | 0.44 | 0.86 |
| 0.5-0.6 | 2 | 0.50 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0018 [-0.2154, +0.0970]
- lineament_between_candidate_and_nearest_well: -0.0904 [-0.1068, +0.0010]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0785, +0.2195]
- lineament_between_candidate_and_nearest_well: +0.0841 [-0.0001, +0.0990]

**ccs36 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0229 [-0.4349, +0.1755]
- lineament_between_candidate_and_nearest_well: -0.1746 [-0.2057, +0.0011]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
