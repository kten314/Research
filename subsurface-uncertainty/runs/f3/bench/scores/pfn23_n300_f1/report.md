# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.082 | 0.258 | 0.046 | 0.936 | 0.87 | 87/334 | 21.0 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (pfn23): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 134 | 0.02 | 0.00 |
| 0.1-0.2 | 39 | 0.14 | 0.13 |
| 0.2-0.3 | 40 | 0.25 | 0.20 |
| 0.3-0.4 | 33 | 0.36 | 0.24 |
| 0.4-0.5 | 24 | 0.45 | 0.33 |
| 0.5-0.6 | 13 | 0.55 | 0.54 |
| 0.6-0.7 | 5 | 0.67 | 1.00 |
| 0.7-0.8 | 1 | 0.76 | 1.00 |
| 0.8-0.9 | 7 | 0.85 | 1.00 |
| 0.9-1.0 | 38 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0334 [-0.0160, +0.0591]
- lineament_between_candidate_and_nearest_well: +0.0130 [-0.0137, +0.0579]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**pfn23 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0123 [-0.0319, +0.0510]
- lineament_between_candidate_and_nearest_well: +0.0140 [-0.0101, +0.0302]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
