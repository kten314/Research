# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.032 | 0.126 | 0.067 | 0.990 | 0.91 | 64/266 | 2.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs36): Brier 0.0472, ECE 0.0517, reservoir fraction 0.035.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 160 | 0.01 | 0.00 |
| 0.1-0.2 | 35 | 0.16 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 8 | 0.55 | 1.00 |
| 0.6-0.7 | 12 | 0.64 | 0.75 |
| 0.7-0.8 | 11 | 0.75 | 1.00 |
| 0.8-0.9 | 16 | 0.85 | 0.88 |
| 0.9-1.0 | 15 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0051 [-0.0080, +0.0552]
- lineament_between_candidate_and_nearest_well: -0.0138 [-0.0179, +0.0036]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**ccs36 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0988 [-0.0002, +0.2041]
- lineament_between_candidate_and_nearest_well: +0.0680 [-0.0092, +0.0821]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
