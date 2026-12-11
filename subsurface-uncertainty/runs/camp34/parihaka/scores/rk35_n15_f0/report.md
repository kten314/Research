# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.378 | 4.095 | 0.402 | 0.317 | 0.00 | 58/266 | 58.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.436 | 1.101 | 0.515 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.431 | 1.090 | 0.511 | 0.440 | 0.13 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (rk35): Brier 0.0618, ECE 0.0644, reservoir fraction 0.035.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 192 | 0.00 | 0.30 |
| 0.1-0.2 | 12 | 0.16 | 0.08 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.31 | 0.00 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 5 | 0.54 | 0.00 |
| 0.6-0.7 | 6 | 0.66 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 13 | 0.82 | 0.00 |
| 0.9-1.0 | 30 | 0.97 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1423 [-0.2499, +0.2293]
- lineament_between_candidate_and_nearest_well: -0.1826 [-0.2156, -0.0130] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0785, +0.2195]
- lineament_between_candidate_and_nearest_well: +0.0841 [-0.0001, +0.0990]

**rk35 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1212 [-0.4694, +0.2851]
- lineament_between_candidate_and_nearest_well: -0.2667 [-0.3145, -0.0250] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
