# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.084 | 0.277 | 0.097 | 0.937 | 0.90 | 94/334 | 22.8 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (c26): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 101 | 0.03 | 0.00 |
| 0.1-0.2 | 50 | 0.16 | 0.04 |
| 0.2-0.3 | 22 | 0.25 | 0.14 |
| 0.3-0.4 | 67 | 0.35 | 0.22 |
| 0.4-0.5 | 23 | 0.44 | 0.22 |
| 0.5-0.6 | 14 | 0.53 | 0.36 |
| 0.6-0.7 | 9 | 0.69 | 1.00 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 5 | 0.85 | 1.00 |
| 0.9-1.0 | 40 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0344 [-0.0009, +0.0476]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0110, +0.0566]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**c26 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0133 [-0.0340, +0.0567]
- lineament_between_candidate_and_nearest_well: +0.0164 [-0.0074, +0.0322]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
