# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.178 | 0.496 | 0.184 | 0.856 | 0.63 | 179/334 | 42.8 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (c26): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 93 | 0.01 | 0.00 |
| 0.1-0.2 | 15 | 0.14 | 0.00 |
| 0.2-0.3 | 10 | 0.25 | 0.10 |
| 0.3-0.4 | 37 | 0.36 | 0.14 |
| 0.4-0.5 | 16 | 0.44 | 0.38 |
| 0.5-0.6 | 21 | 0.54 | 0.14 |
| 0.6-0.7 | 54 | 0.65 | 0.43 |
| 0.7-0.8 | 21 | 0.75 | 0.33 |
| 0.8-0.9 | 40 | 0.83 | 0.40 |
| 0.9-1.0 | 27 | 0.98 | 0.96 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0569 [-0.0260, +0.0890]
- lineament_between_candidate_and_nearest_well: +0.0249 [-0.0008, +0.0852]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**c26 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0492 [-0.0268, +0.0952]
- lineament_between_candidate_and_nearest_well: +0.0110 [-0.0108, +0.0570]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
