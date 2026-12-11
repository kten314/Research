# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.167 | 2.249 | 0.172 | 0.823 | 0.62 | 81/266 | 21.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (rk35): Brier 0.0626, ECE 0.0632, reservoir fraction 0.035.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 184 | 0.00 | 0.06 |
| 0.3-0.4 | 1 | 0.31 | 1.00 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 2 | 0.53 | 0.00 |
| 0.6-0.7 | 2 | 0.66 | 1.00 |
| 0.9-1.0 | 76 | 1.00 | 0.58 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0335 [-0.1492, +0.0527]
- lineament_between_candidate_and_nearest_well: +0.0320 [+0.0157, +0.0520] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**rk35 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0601 [-0.1505, +0.2048]
- lineament_between_candidate_and_nearest_well: +0.1138 [+0.0160, +0.1509] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
