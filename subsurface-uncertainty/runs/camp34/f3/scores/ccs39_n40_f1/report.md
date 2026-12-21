# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.182 | 0.547 | 0.204 | 0.882 | 0.72 | 188/334 | 46.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.408 | 1.038 | 0.465 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.394 | 1.005 | 0.456 | 0.868 | 0.82 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs39): Brier 0.0457, ECE 0.0471, reservoir fraction 0.058.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 97 | 0.01 | 0.00 |
| 0.1-0.2 | 13 | 0.17 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.14 |
| 0.3-0.4 | 29 | 0.35 | 0.17 |
| 0.4-0.5 | 15 | 0.44 | 0.07 |
| 0.5-0.6 | 31 | 0.54 | 0.16 |
| 0.6-0.7 | 33 | 0.66 | 0.36 |
| 0.7-0.8 | 26 | 0.75 | 0.27 |
| 0.8-0.9 | 38 | 0.85 | 0.50 |
| 0.9-1.0 | 45 | 0.97 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1057 [+0.0373, +0.1574] *
- lineament_between_candidate_and_nearest_well: +0.0092 [-0.0161, +0.0783]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0342 [-0.0375, +0.1775]
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0170, +0.1160]

**ccs39 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0714 [-0.0206, +0.1122]
- lineament_between_candidate_and_nearest_well: +0.0135 [-0.0377, +0.0266]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
