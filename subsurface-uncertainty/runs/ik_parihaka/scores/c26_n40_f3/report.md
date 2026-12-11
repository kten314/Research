# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.115 | 0.337 | 0.101 | 0.928 | 0.73 | 56/302 | 28.6 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (c26): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 168 | 0.03 | 0.01 |
| 0.1-0.2 | 32 | 0.16 | 0.28 |
| 0.2-0.3 | 13 | 0.25 | 0.54 |
| 0.3-0.4 | 33 | 0.34 | 0.64 |
| 0.4-0.5 | 9 | 0.44 | 0.56 |
| 0.5-0.6 | 23 | 0.53 | 0.65 |
| 0.6-0.7 | 17 | 0.65 | 0.94 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 2 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0763, +0.0575]
- lineament_between_candidate_and_nearest_well: -0.0102 [-0.0508, +0.0160]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**c26 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0074 [-0.0458, +0.0532]
- lineament_between_candidate_and_nearest_well: +0.0424 [-0.0002, +0.0514]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
