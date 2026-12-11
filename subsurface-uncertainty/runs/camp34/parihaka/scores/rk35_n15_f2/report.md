# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.235 | 2.435 | 0.220 | 0.661 | 0.44 | 57/273 | 38.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (rk35): Brier 0.0580, ECE 0.0596, reservoir fraction 0.035.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 191 | 0.00 | 0.16 |
| 0.1-0.2 | 10 | 0.17 | 0.50 |
| 0.2-0.3 | 4 | 0.25 | 0.25 |
| 0.3-0.4 | 11 | 0.36 | 0.45 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 8 | 0.53 | 0.62 |
| 0.6-0.7 | 4 | 0.67 | 0.50 |
| 0.7-0.8 | 7 | 0.75 | 0.29 |
| 0.8-0.9 | 6 | 0.88 | 0.33 |
| 0.9-1.0 | 31 | 0.99 | 0.45 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0202 [-0.1373, +0.2232]
- lineament_between_candidate_and_nearest_well: -0.0454 [-0.0748, +0.0544]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**rk35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0248 [-0.1377, +0.2380]
- lineament_between_candidate_and_nearest_well: -0.0471 [-0.0745, +0.0571]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
