# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.093 | 0.295 | 0.104 | 0.918 | 0.91 | 72/334 | 20.0 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (pfn20): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 138 | 0.02 | 0.00 |
| 0.1-0.2 | 53 | 0.14 | 0.32 |
| 0.2-0.3 | 35 | 0.25 | 0.11 |
| 0.3-0.4 | 36 | 0.35 | 0.14 |
| 0.4-0.5 | 22 | 0.44 | 0.50 |
| 0.5-0.6 | 8 | 0.54 | 1.00 |
| 0.6-0.7 | 4 | 0.64 | 1.00 |
| 0.7-0.8 | 6 | 0.76 | 1.00 |
| 0.8-0.9 | 7 | 0.87 | 1.00 |
| 0.9-1.0 | 25 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0464 [-0.0018, +0.0775]
- lineament_between_candidate_and_nearest_well: +0.0043 [-0.0254, +0.0520]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**pfn20 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0253 [-0.0223, +0.0627]
- lineament_between_candidate_and_nearest_well: +0.0053 [-0.0188, +0.0160]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
