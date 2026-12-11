# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.064 | 0.204 | 0.095 | 0.984 | 0.89 | 75/266 | 6.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapblk): Brier 0.0555, ECE 0.0635, reservoir fraction 0.035.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 135 | 0.00 | 0.00 |
| 0.1-0.2 | 8 | 0.15 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 44 | 0.34 | 0.00 |
| 0.4-0.5 | 24 | 0.44 | 0.54 |
| 0.5-0.6 | 20 | 0.56 | 0.75 |
| 0.6-0.7 | 5 | 0.64 | 0.80 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 2 | 0.81 | 1.00 |
| 0.9-1.0 | 22 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0340 [+0.0067, +0.0702] *
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0242, +0.0011]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**ik_mapblk minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1276 [+0.0055, +0.2293] *
- lineament_between_candidate_and_nearest_well: +0.0582 [-0.0083, +0.0759]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
