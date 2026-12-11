# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.189 | 0.547 | 0.165 | 0.728 | 0.35 | 191/338 | 50.2 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (c26): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 43 | 0.05 | 0.00 |
| 0.1-0.2 | 37 | 0.15 | 0.00 |
| 0.2-0.3 | 12 | 0.25 | 0.00 |
| 0.3-0.4 | 55 | 0.35 | 0.09 |
| 0.4-0.5 | 36 | 0.44 | 0.44 |
| 0.5-0.6 | 113 | 0.52 | 0.42 |
| 0.6-0.7 | 31 | 0.65 | 0.23 |
| 0.7-0.8 | 6 | 0.75 | 0.33 |
| 0.8-0.9 | 5 | 0.84 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0061 [-0.0259, +0.0676]
- lineament_between_candidate_and_nearest_well: -0.0383 [-0.0788, +0.0079]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**c26 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0450 [-0.0028, +0.0886]
- lineament_between_candidate_and_nearest_well: -0.0929 [-0.1542, -0.0143] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
