# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.378 | 4.288 | 0.398 | 0.722 | 0.82 | 250/330 | 61.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (rk35): Brier 0.1093, ECE 0.1115, reservoir fraction 0.101.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 66 | 0.00 | 0.00 |
| 0.1-0.2 | 3 | 0.17 | 0.00 |
| 0.3-0.4 | 11 | 0.38 | 0.00 |
| 0.5-0.6 | 11 | 0.55 | 0.09 |
| 0.6-0.7 | 51 | 0.64 | 0.22 |
| 0.7-0.8 | 5 | 0.75 | 0.60 |
| 0.8-0.9 | 10 | 0.84 | 0.70 |
| 0.9-1.0 | 173 | 1.00 | 0.43 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1618 [-0.0042, +0.2930]
- lineament_between_candidate_and_nearest_well: -0.0923 [-0.1313, +0.0286]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**rk35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2073 [-0.0298, +0.3759]
- lineament_between_candidate_and_nearest_well: -0.1003 [-0.2011, +0.0383]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
