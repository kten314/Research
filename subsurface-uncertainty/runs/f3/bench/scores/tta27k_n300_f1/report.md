# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.089 | 0.279 | 0.070 | 0.918 | 0.88 | 99/334 | 26.8 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (tta27k): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 118 | 0.01 | 0.01 |
| 0.1-0.2 | 32 | 0.15 | 0.09 |
| 0.2-0.3 | 44 | 0.26 | 0.20 |
| 0.3-0.4 | 41 | 0.35 | 0.22 |
| 0.4-0.5 | 32 | 0.45 | 0.19 |
| 0.5-0.6 | 11 | 0.54 | 0.36 |
| 0.6-0.7 | 6 | 0.65 | 0.83 |
| 0.7-0.8 | 4 | 0.74 | 1.00 |
| 0.8-0.9 | 6 | 0.86 | 1.00 |
| 0.9-1.0 | 40 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0397 [+0.0005, +0.0596] *
- lineament_between_candidate_and_nearest_well: +0.0144 [-0.0113, +0.0535]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**tta27k minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0186 [-0.0302, +0.0589]
- lineament_between_candidate_and_nearest_well: +0.0155 [-0.0077, +0.0311]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
