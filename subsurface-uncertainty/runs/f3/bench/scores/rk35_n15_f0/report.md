# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.218 | 2.050 | 0.240 | 0.814 | 0.59 | 163/338 | 49.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (rk35): Brier 0.0556, ECE 0.0594, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 161 | 0.00 | 0.05 |
| 0.1-0.2 | 5 | 0.17 | 0.40 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 8 | 0.36 | 0.62 |
| 0.4-0.5 | 10 | 0.44 | 0.50 |
| 0.5-0.6 | 45 | 0.51 | 0.04 |
| 0.6-0.7 | 7 | 0.65 | 0.29 |
| 0.8-0.9 | 2 | 0.84 | 0.00 |
| 0.9-1.0 | 99 | 1.00 | 0.55 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1536 [+0.0435, +0.2860] *
- lineament_between_candidate_and_nearest_well: -0.0332 [-0.0718, -0.0035] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**rk35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1681 [+0.0413, +0.3189] *
- lineament_between_candidate_and_nearest_well: -0.0339 [-0.0721, -0.0084] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
