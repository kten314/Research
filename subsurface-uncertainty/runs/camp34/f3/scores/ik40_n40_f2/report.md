# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.048 | 0.372 | 0.073 | 0.953 | 0.99 | 75/348 | 8.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.263 | 0.719 | 0.272 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.254 | 0.700 | 0.262 | 0.718 | 0.63 | 347/348 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik40): Brier 0.0240, ECE 0.0255, reservoir fraction 0.056.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 252 | 0.01 | 0.03 |
| 0.1-0.2 | 10 | 0.14 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.67 |
| 0.3-0.4 | 8 | 0.34 | 0.62 |
| 0.4-0.5 | 2 | 0.44 | 1.00 |
| 0.5-0.6 | 11 | 0.52 | 0.91 |
| 0.6-0.7 | 13 | 0.66 | 1.00 |
| 0.7-0.8 | 7 | 0.75 | 1.00 |
| 0.8-0.9 | 16 | 0.84 | 1.00 |
| 0.9-1.0 | 26 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0094 [-0.0453, +0.0326]
- lineament_between_candidate_and_nearest_well: -0.0055 [-0.0215, +0.0111]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0129 [+0.0061, +0.0191] *
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0001, +0.0053] *

**ik40 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0223 [-0.0548, +0.0153]
- lineament_between_candidate_and_nearest_well: -0.0091 [-0.0252, +0.0078]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
