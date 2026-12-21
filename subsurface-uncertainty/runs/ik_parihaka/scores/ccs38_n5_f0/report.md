# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.047 | 0.199 | 0.134 | 0.990 | 0.92 | 64/266 | 2.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs38): Brier 0.0414, ECE 0.0473, reservoir fraction 0.035.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 92 | 0.03 | 0.00 |
| 0.1-0.2 | 71 | 0.15 | 0.00 |
| 0.2-0.3 | 27 | 0.25 | 0.00 |
| 0.3-0.4 | 12 | 0.32 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 5 | 0.54 | 0.80 |
| 0.6-0.7 | 21 | 0.67 | 0.90 |
| 0.7-0.8 | 17 | 0.75 | 0.94 |
| 0.8-0.9 | 15 | 0.83 | 0.93 |
| 0.9-1.0 | 4 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0053 [-0.0136, +0.0280]
- lineament_between_candidate_and_nearest_well: -0.0109 [-0.0151, +0.0070]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**ccs38 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0989 [+0.0083, +0.1960] *
- lineament_between_candidate_and_nearest_well: +0.0710 [-0.0060, +0.0849]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
