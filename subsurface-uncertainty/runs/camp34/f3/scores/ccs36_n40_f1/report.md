# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.378 | 3.534 | 0.426 | 0.824 | 0.51 | 235/334 | 59.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.408 | 1.038 | 0.465 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.394 | 1.005 | 0.456 | 0.868 | 0.82 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs36): Brier 0.0780, ECE 0.0861, reservoir fraction 0.058.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 57 | 0.03 | 0.00 |
| 0.1-0.2 | 34 | 0.15 | 0.00 |
| 0.2-0.3 | 5 | 0.25 | 0.00 |
| 0.3-0.4 | 3 | 0.35 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 11 | 0.52 | 0.00 |
| 0.6-0.7 | 5 | 0.64 | 0.00 |
| 0.7-0.8 | 7 | 0.75 | 0.14 |
| 0.8-0.9 | 25 | 0.86 | 0.16 |
| 0.9-1.0 | 186 | 0.99 | 0.44 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2558 [+0.0967, +0.3759] *
- lineament_between_candidate_and_nearest_well: +0.0055 [-0.0309, +0.1404]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0342 [-0.0375, +0.1775]
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0170, +0.1160]

**ccs36 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2216 [+0.1112, +0.2971] *
- lineament_between_candidate_and_nearest_well: +0.0098 [-0.0230, +0.0322]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
