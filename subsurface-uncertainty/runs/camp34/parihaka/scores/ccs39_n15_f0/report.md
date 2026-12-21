# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.193 | 0.582 | 0.143 | 0.440 | 0.21 | 29/266 | 41.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.436 | 1.101 | 0.515 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.431 | 1.090 | 0.511 | 0.440 | 0.13 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs39): Brier 0.0481, ECE 0.0562, reservoir fraction 0.035.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 10 | 0.06 | 0.30 |
| 0.1-0.2 | 64 | 0.17 | 0.23 |
| 0.2-0.3 | 60 | 0.25 | 0.32 |
| 0.3-0.4 | 103 | 0.34 | 0.16 |
| 0.4-0.5 | 18 | 0.44 | 0.22 |
| 0.5-0.6 | 10 | 0.51 | 0.10 |
| 0.6-0.7 | 1 | 0.62 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0102 [-0.2052, +0.1063]
- lineament_between_candidate_and_nearest_well: -0.0848 [-0.0995, +0.0188]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0785, +0.2195]
- lineament_between_candidate_and_nearest_well: +0.0841 [-0.0001, +0.0990]

**ccs39 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0312 [-0.4247, +0.1857]
- lineament_between_candidate_and_nearest_well: -0.1690 [-0.1985, +0.0187]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
