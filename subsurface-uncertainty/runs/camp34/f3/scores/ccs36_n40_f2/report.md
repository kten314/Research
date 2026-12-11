# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.037 | 0.232 | 0.040 | 0.972 | 0.96 | 88/348 | 7.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.263 | 0.719 | 0.272 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.254 | 0.700 | 0.262 | 0.718 | 0.63 | 347/348 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs36): Brier 0.0214, ECE 0.0163, reservoir fraction 0.056.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 193 | 0.03 | 0.02 |
| 0.1-0.2 | 62 | 0.14 | 0.02 |
| 0.2-0.3 | 3 | 0.25 | 0.33 |
| 0.3-0.4 | 2 | 0.31 | 0.50 |
| 0.7-0.8 | 2 | 0.75 | 0.50 |
| 0.8-0.9 | 8 | 0.84 | 0.62 |
| 0.9-1.0 | 78 | 0.99 | 0.96 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0022 [-0.0246, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0475, +0.0093]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0129 [+0.0061, +0.0191] *
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0001, +0.0053] *

**ccs36 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0338, +0.0064]
- lineament_between_candidate_and_nearest_well: -0.0246 [-0.0512, +0.0068]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
