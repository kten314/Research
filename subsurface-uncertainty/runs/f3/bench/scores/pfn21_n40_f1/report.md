# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.123 | 0.372 | 0.189 | 0.875 | 0.87 | 111/334 | 38.6 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (pfn21): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 140 | 0.04 | 0.01 |
| 0.1-0.2 | 30 | 0.14 | 0.37 |
| 0.2-0.3 | 27 | 0.24 | 0.56 |
| 0.3-0.4 | 26 | 0.35 | 0.04 |
| 0.4-0.5 | 18 | 0.44 | 0.00 |
| 0.5-0.6 | 36 | 0.54 | 0.06 |
| 0.6-0.7 | 18 | 0.64 | 0.94 |
| 0.7-0.8 | 10 | 0.76 | 1.00 |
| 0.8-0.9 | 16 | 0.86 | 1.00 |
| 0.9-1.0 | 13 | 0.92 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0509 [-0.0414, +0.0788]
- lineament_between_candidate_and_nearest_well: +0.0046 [-0.0162, +0.0537]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**pfn21 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0433 [+0.0012, +0.0881] *
- lineament_between_candidate_and_nearest_well: -0.0093 [-0.0264, +0.0151]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
