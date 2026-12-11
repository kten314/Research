# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.097 | 0.565 | 0.117 | 0.942 | 0.88 | 55/302 | 23.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (rk35): Brier 0.0574, ECE 0.0610, reservoir fraction 0.036.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 193 | 0.00 | 0.03 |
| 0.1-0.2 | 15 | 0.17 | 0.13 |
| 0.2-0.3 | 8 | 0.25 | 0.12 |
| 0.3-0.4 | 31 | 0.36 | 0.84 |
| 0.4-0.5 | 9 | 0.44 | 0.89 |
| 0.5-0.6 | 7 | 0.54 | 1.00 |
| 0.6-0.7 | 8 | 0.67 | 0.88 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 4 | 0.86 | 0.75 |
| 0.9-1.0 | 23 | 0.99 | 0.83 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0037 [-0.0207, +0.0729]
- lineament_between_candidate_and_nearest_well: -0.0198 [-0.0609, +0.0101]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**rk35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0302, +0.0400]
- lineament_between_candidate_and_nearest_well: +0.0219 [-0.0002, +0.0398]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
