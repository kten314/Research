# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.170 | 1.254 | 0.133 | 0.687 | 0.56 | 78/338 | 38.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.201 | 0.594 | 0.226 | 0.773 | 0.59 | 20/338 | 35.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (rk35): Brier 0.0466, ECE 0.0480, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 180 | 0.01 | 0.15 |
| 0.1-0.2 | 40 | 0.15 | 0.10 |
| 0.2-0.3 | 14 | 0.25 | 0.21 |
| 0.3-0.4 | 26 | 0.33 | 0.15 |
| 0.4-0.5 | 11 | 0.44 | 0.18 |
| 0.5-0.6 | 16 | 0.54 | 0.50 |
| 0.6-0.7 | 16 | 0.66 | 0.50 |
| 0.7-0.8 | 16 | 0.75 | 0.69 |
| 0.8-0.9 | 10 | 0.86 | 0.50 |
| 0.9-1.0 | 9 | 0.97 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0143 [-0.0400, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0015 [-0.0471, +0.0698]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0392 [+0.0101, +0.0834] *
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0072, +0.0153]

**rk35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0249 [-0.0513, +0.0534]
- lineament_between_candidate_and_nearest_well: -0.0032 [-0.0451, +0.0545]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
