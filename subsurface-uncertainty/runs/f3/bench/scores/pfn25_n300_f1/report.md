# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.090 | 0.282 | 0.068 | 0.917 | 0.90 | 96/334 | 26.6 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (pfn25): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 122 | 0.01 | 0.00 |
| 0.1-0.2 | 44 | 0.16 | 0.16 |
| 0.2-0.3 | 41 | 0.25 | 0.20 |
| 0.3-0.4 | 31 | 0.34 | 0.26 |
| 0.4-0.5 | 31 | 0.45 | 0.13 |
| 0.5-0.6 | 11 | 0.54 | 0.55 |
| 0.6-0.7 | 7 | 0.66 | 1.00 |
| 0.7-0.8 | 6 | 0.76 | 1.00 |
| 0.8-0.9 | 8 | 0.87 | 1.00 |
| 0.9-1.0 | 33 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0444 [+0.0032, +0.0704] *
- lineament_between_candidate_and_nearest_well: +0.0129 [-0.0123, +0.0532]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**pfn25 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0233 [-0.0255, +0.0650]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0088, +0.0296]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
