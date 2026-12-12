# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.291 | 0.987 | 0.386 | 0.899 | 0.75 | 237/334 | 60.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.408 | 1.038 | 0.465 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.394 | 1.005 | 0.456 | 0.868 | 0.82 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs37): Brier 0.0664, ECE 0.0805, reservoir fraction 0.058.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 8 | 0.05 | 0.00 |
| 0.1-0.2 | 46 | 0.17 | 0.00 |
| 0.2-0.3 | 18 | 0.25 | 0.00 |
| 0.3-0.4 | 25 | 0.34 | 0.00 |
| 0.4-0.5 | 9 | 0.44 | 0.00 |
| 0.5-0.6 | 12 | 0.52 | 0.00 |
| 0.6-0.7 | 28 | 0.66 | 0.11 |
| 0.7-0.8 | 26 | 0.75 | 0.27 |
| 0.8-0.9 | 87 | 0.84 | 0.24 |
| 0.9-1.0 | 75 | 0.97 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1770 [+0.0587, +0.2759] *
- lineament_between_candidate_and_nearest_well: +0.0016 [-0.0229, +0.1000]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0342 [-0.0375, +0.1775]
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0170, +0.1160]

**ccs37 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1428 [+0.0676, +0.1816] *
- lineament_between_candidate_and_nearest_well: +0.0059 [-0.0340, +0.0204]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
