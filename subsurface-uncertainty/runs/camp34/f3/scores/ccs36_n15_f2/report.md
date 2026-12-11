# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.314 | 0.866 | 0.420 | 0.883 | 0.90 | 310/348 | 91.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.360 | 0.923 | 0.414 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.351 | 0.904 | 0.425 | 0.824 | 0.90 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs36): Brier 0.0703, ECE 0.0845, reservoir fraction 0.056.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 9 | 0.01 | 0.00 |
| 0.1-0.2 | 8 | 0.15 | 0.25 |
| 0.2-0.3 | 4 | 0.25 | 0.25 |
| 0.3-0.4 | 17 | 0.36 | 0.00 |
| 0.4-0.5 | 20 | 0.44 | 0.05 |
| 0.5-0.6 | 56 | 0.53 | 0.05 |
| 0.6-0.7 | 72 | 0.66 | 0.06 |
| 0.7-0.8 | 48 | 0.75 | 0.08 |
| 0.8-0.9 | 65 | 0.85 | 0.43 |
| 0.9-1.0 | 49 | 0.96 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1324 [+0.0594, +0.1732] *
- lineament_between_candidate_and_nearest_well: +0.0293 [-0.0217, +0.0525]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0444 [+0.0110, +0.1047] *
- lineament_between_candidate_and_nearest_well: +0.0507 [-0.0078, +0.0552]

**ccs36 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0880 [+0.0401, +0.1190] *
- lineament_between_candidate_and_nearest_well: -0.0214 [-0.0344, +0.0494]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
