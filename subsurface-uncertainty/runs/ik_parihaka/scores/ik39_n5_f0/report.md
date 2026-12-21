# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.063 | 0.248 | 0.190 | 0.997 | 0.96 | 64/266 | 2.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik39): Brier 0.0451, ECE 0.0539, reservoir fraction 0.035.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 77 | 0.04 | 0.00 |
| 0.1-0.2 | 56 | 0.16 | 0.00 |
| 0.2-0.3 | 44 | 0.25 | 0.00 |
| 0.3-0.4 | 25 | 0.34 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.25 |
| 0.5-0.6 | 26 | 0.55 | 0.88 |
| 0.6-0.7 | 21 | 0.66 | 1.00 |
| 0.7-0.8 | 7 | 0.75 | 1.00 |
| 0.8-0.9 | 6 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0024 [-0.0245, +0.0244]
- lineament_between_candidate_and_nearest_well: -0.0192 [-0.0251, +0.0111]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**ik39 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0960 [+0.0138, +0.1851] *
- lineament_between_candidate_and_nearest_well: +0.0626 [-0.0039, +0.0749]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
