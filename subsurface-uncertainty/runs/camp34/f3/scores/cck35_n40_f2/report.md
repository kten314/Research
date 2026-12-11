# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.039 | 0.214 | 0.038 | 0.959 | 0.97 | 88/348 | 7.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.263 | 0.719 | 0.272 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.254 | 0.700 | 0.262 | 0.718 | 0.63 | 347/348 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (cck35): Brier 0.0207, ECE 0.0118, reservoir fraction 0.056.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 188 | 0.03 | 0.03 |
| 0.1-0.2 | 66 | 0.13 | 0.03 |
| 0.2-0.3 | 5 | 0.25 | 0.00 |
| 0.3-0.4 | 1 | 0.31 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 1 | 0.50 | 1.00 |
| 0.6-0.7 | 11 | 0.66 | 0.64 |
| 0.7-0.8 | 8 | 0.75 | 0.75 |
| 0.8-0.9 | 17 | 0.85 | 0.94 |
| 0.9-1.0 | 50 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0013 [-0.0265, +0.0295]
- lineament_between_candidate_and_nearest_well: -0.0146 [-0.0360, +0.0058]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0129 [+0.0061, +0.0191] *
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0001, +0.0053] *

**cck35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0142 [-0.0343, +0.0109]
- lineament_between_candidate_and_nearest_well: -0.0182 [-0.0397, +0.0035]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
