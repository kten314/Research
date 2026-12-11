# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.091 | 1.086 | 0.095 | 0.873 | 0.81 | 52/266 | 13.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapseisblk): Brier 0.0513, ECE 0.0516, reservoir fraction 0.035.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 211 | 0.00 | 0.06 |
| 0.1-0.2 | 3 | 0.17 | 1.00 |
| 0.5-0.6 | 1 | 0.50 | 0.00 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.9-1.0 | 49 | 1.00 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0072 [-0.0326, +0.0796]
- lineament_between_candidate_and_nearest_well: -0.0378 [-0.0433, +0.0199]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**ik_mapseisblk minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1009 [+0.0054, +0.1792] *
- lineament_between_candidate_and_nearest_well: +0.0441 [-0.0070, +0.0567]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
