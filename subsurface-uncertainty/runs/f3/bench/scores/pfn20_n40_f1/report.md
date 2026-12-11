# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.128 | 0.398 | 0.193 | 0.872 | 0.87 | 113/334 | 39.4 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (pfn20): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 120 | 0.05 | 0.01 |
| 0.1-0.2 | 64 | 0.14 | 0.38 |
| 0.2-0.3 | 18 | 0.25 | 0.17 |
| 0.3-0.4 | 18 | 0.36 | 0.06 |
| 0.4-0.5 | 31 | 0.45 | 0.00 |
| 0.5-0.6 | 32 | 0.55 | 0.22 |
| 0.6-0.7 | 19 | 0.64 | 1.00 |
| 0.7-0.8 | 19 | 0.75 | 1.00 |
| 0.8-0.9 | 12 | 0.83 | 1.00 |
| 0.9-1.0 | 1 | 0.91 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0466 [-0.0594, +0.0781]
- lineament_between_candidate_and_nearest_well: +0.0070 [-0.0133, +0.0551]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**pfn20 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0390 [+0.0025, +0.0821] *
- lineament_between_candidate_and_nearest_well: -0.0068 [-0.0240, +0.0171]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
