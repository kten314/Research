# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.337 | 4.590 | 0.337 | 0.460 | 0.05 | 25/302 | 57.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (rk35): Brier 0.0598, ECE 0.0601, reservoir fraction 0.036.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 275 | 0.00 | 0.29 |
| 0.1-0.2 | 2 | 0.12 | 0.50 |
| 0.5-0.6 | 1 | 0.50 | 0.00 |
| 0.7-0.8 | 2 | 0.75 | 0.50 |
| 0.9-1.0 | 22 | 1.00 | 0.05 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1804 [+0.0097, +0.2540] *
- lineament_between_candidate_and_nearest_well: -0.0594 [-0.0783, +0.1066]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1948 [+0.0000, +0.3617]
- lineament_between_candidate_and_nearest_well: -0.0917 [-0.1316, +0.0449]

**rk35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0144 [-0.1577, +0.0173]
- lineament_between_candidate_and_nearest_well: +0.0323 [+0.0182, +0.0617] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
