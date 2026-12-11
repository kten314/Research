# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.350 | 0.960 | 0.393 | 0.619 | 0.43 | 293/334 | 89.4 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (xsurv): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 2 | 0.08 | 0.00 |
| 0.1-0.2 | 8 | 0.14 | 0.38 |
| 0.2-0.3 | 14 | 0.24 | 0.14 |
| 0.3-0.4 | 17 | 0.35 | 0.12 |
| 0.4-0.5 | 33 | 0.46 | 0.15 |
| 0.5-0.6 | 46 | 0.56 | 0.20 |
| 0.6-0.7 | 53 | 0.64 | 0.23 |
| 0.7-0.8 | 89 | 0.74 | 0.28 |
| 0.8-0.9 | 54 | 0.85 | 0.46 |
| 0.9-1.0 | 18 | 0.94 | 0.22 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0192 [-0.0098, +0.1233]
- lineament_between_candidate_and_nearest_well: -0.0267 [-0.0386, +0.0867]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**xsurv minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0116 [-0.0461, +0.1818]
- lineament_between_candidate_and_nearest_well: -0.0406 [-0.0611, +0.0316]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
