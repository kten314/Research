# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.040 | 0.157 | 0.066 | 0.981 | 1.00 | 78/348 | 8.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.263 | 0.719 | 0.272 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.254 | 0.700 | 0.262 | 0.718 | 0.63 | 347/348 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs39): Brier 0.0179, ECE 0.0087, reservoir fraction 0.056.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 184 | 0.03 | 0.01 |
| 0.1-0.2 | 64 | 0.15 | 0.09 |
| 0.2-0.3 | 12 | 0.25 | 0.00 |
| 0.3-0.4 | 10 | 0.34 | 0.50 |
| 0.4-0.5 | 4 | 0.44 | 0.50 |
| 0.5-0.6 | 2 | 0.53 | 1.00 |
| 0.6-0.7 | 12 | 0.67 | 1.00 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 19 | 0.85 | 1.00 |
| 0.9-1.0 | 38 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0071 [-0.0359, +0.0221]
- lineament_between_candidate_and_nearest_well: -0.0000 [-0.0092, +0.0096]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0129 [+0.0061, +0.0191] *
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0001, +0.0053] *

**ccs39 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0199 [-0.0446, +0.0074]
- lineament_between_candidate_and_nearest_well: -0.0036 [-0.0130, +0.0067]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
