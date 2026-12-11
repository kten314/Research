# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.221 | 2.073 | 0.187 | 0.745 | 0.56 | 105/330 | 42.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (rk35): Brier 0.0997, ECE 0.0958, reservoir fraction 0.101.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 188 | 0.00 | 0.14 |
| 0.1-0.2 | 18 | 0.15 | 0.33 |
| 0.2-0.3 | 8 | 0.25 | 0.25 |
| 0.3-0.4 | 11 | 0.33 | 0.36 |
| 0.4-0.5 | 3 | 0.44 | 0.33 |
| 0.5-0.6 | 12 | 0.54 | 0.42 |
| 0.6-0.7 | 11 | 0.65 | 0.55 |
| 0.7-0.8 | 7 | 0.75 | 0.71 |
| 0.8-0.9 | 10 | 0.86 | 0.80 |
| 0.9-1.0 | 62 | 0.99 | 0.53 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0646 [-0.1069, +0.1240]
- lineament_between_candidate_and_nearest_well: -0.0727 [-0.1230, +0.0338]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**rk35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0982 [-0.0089, +0.2324]
- lineament_between_candidate_and_nearest_well: -0.0585 [-0.0854, +0.0338]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
