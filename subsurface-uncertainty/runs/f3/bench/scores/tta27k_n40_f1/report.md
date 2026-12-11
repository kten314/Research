# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.187 | 0.510 | 0.198 | 0.857 | 0.84 | 174/334 | 51.8 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (tta27k): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 90 | 0.01 | 0.00 |
| 0.1-0.2 | 4 | 0.15 | 0.00 |
| 0.2-0.3 | 29 | 0.25 | 0.10 |
| 0.3-0.4 | 37 | 0.36 | 0.38 |
| 0.4-0.5 | 50 | 0.43 | 0.24 |
| 0.6-0.7 | 6 | 0.65 | 0.00 |
| 0.7-0.8 | 44 | 0.76 | 0.00 |
| 0.8-0.9 | 28 | 0.84 | 0.43 |
| 0.9-1.0 | 46 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1267 [+0.0544, +0.1475] *
- lineament_between_candidate_and_nearest_well: -0.0181 [-0.0690, +0.0722]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**tta27k minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1191 [+0.0245, +0.2044] *
- lineament_between_candidate_and_nearest_well: -0.0320 [-0.0746, +0.0171]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
