# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.046 | 0.311 | 0.070 | 0.960 | 0.99 | 79/348 | 8.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.263 | 0.719 | 0.272 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.254 | 0.700 | 0.262 | 0.718 | 0.63 | 347/348 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik39): Brier 0.0264, ECE 0.0209, reservoir fraction 0.056.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 243 | 0.01 | 0.03 |
| 0.1-0.2 | 18 | 0.15 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 7 | 0.34 | 0.71 |
| 0.4-0.5 | 4 | 0.44 | 0.75 |
| 0.5-0.6 | 11 | 0.53 | 0.82 |
| 0.6-0.7 | 14 | 0.66 | 1.00 |
| 0.7-0.8 | 7 | 0.75 | 1.00 |
| 0.8-0.9 | 17 | 0.85 | 1.00 |
| 0.9-1.0 | 26 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0081 [-0.0402, +0.0326]
- lineament_between_candidate_and_nearest_well: -0.0051 [-0.0199, +0.0108]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0129 [+0.0061, +0.0191] *
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0001, +0.0053] *

**ik39 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0209 [-0.0497, +0.0140]
- lineament_between_candidate_and_nearest_well: -0.0087 [-0.0236, +0.0072]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
