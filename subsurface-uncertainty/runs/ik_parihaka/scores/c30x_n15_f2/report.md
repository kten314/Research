# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.153 | 0.439 | 0.157 | 0.897 | 0.58 | 142/273 | 30.0 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (c26): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 114 | 0.02 | 0.00 |
| 0.1-0.2 | 12 | 0.15 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.31 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 15 | 0.54 | 0.07 |
| 0.6-0.7 | 40 | 0.66 | 0.28 |
| 0.7-0.8 | 35 | 0.75 | 0.69 |
| 0.8-0.9 | 40 | 0.84 | 0.62 |
| 0.9-1.0 | 10 | 0.94 | 0.60 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0401 [-0.0738, +0.0966]
- lineament_between_candidate_and_nearest_well: -0.0273 [-0.0359, +0.0229]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**c26 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0049 [-0.0571, +0.0773]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0115, +0.0308]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
