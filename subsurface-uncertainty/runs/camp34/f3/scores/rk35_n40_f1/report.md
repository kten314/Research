# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.267 | 2.638 | 0.305 | 0.851 | 0.60 | 197/334 | 46.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.408 | 1.038 | 0.465 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.394 | 1.005 | 0.456 | 0.868 | 0.82 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (rk35): Brier 0.0705, ECE 0.0732, reservoir fraction 0.058.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 91 | 0.00 | 0.00 |
| 0.1-0.2 | 8 | 0.16 | 0.00 |
| 0.2-0.3 | 22 | 0.25 | 0.00 |
| 0.3-0.4 | 16 | 0.34 | 0.12 |
| 0.4-0.5 | 4 | 0.44 | 0.25 |
| 0.5-0.6 | 27 | 0.54 | 0.11 |
| 0.6-0.7 | 4 | 0.67 | 0.25 |
| 0.7-0.8 | 6 | 0.75 | 0.00 |
| 0.8-0.9 | 16 | 0.84 | 0.25 |
| 0.9-1.0 | 140 | 1.00 | 0.54 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1179 [-0.0579, +0.2157]
- lineament_between_candidate_and_nearest_well: +0.0296 [-0.0306, +0.1354]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0342 [-0.0375, +0.1775]
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0170, +0.1160]

**rk35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0837 [-0.0442, +0.1626]
- lineament_between_candidate_and_nearest_well: +0.0339 [-0.0215, +0.0725]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
