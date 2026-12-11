# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.143 | 0.409 | 0.150 | 0.888 | 0.73 | 167/334 | 40.0 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (pfn23): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 101 | 0.01 | 0.01 |
| 0.1-0.2 | 16 | 0.15 | 0.06 |
| 0.2-0.3 | 28 | 0.25 | 0.04 |
| 0.3-0.4 | 22 | 0.35 | 0.23 |
| 0.4-0.5 | 26 | 0.45 | 0.27 |
| 0.5-0.6 | 32 | 0.55 | 0.28 |
| 0.6-0.7 | 34 | 0.64 | 0.29 |
| 0.7-0.8 | 32 | 0.75 | 0.34 |
| 0.8-0.9 | 11 | 0.84 | 0.91 |
| 0.9-1.0 | 32 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0406 [-0.0559, +0.0712]
- lineament_between_candidate_and_nearest_well: +0.0184 [-0.0075, +0.0719]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**pfn23 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0330 [-0.0211, +0.0675]
- lineament_between_candidate_and_nearest_well: +0.0045 [-0.0175, +0.0266]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
