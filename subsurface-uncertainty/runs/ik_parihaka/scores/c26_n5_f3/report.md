# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.213 | 0.917 | 0.206 | 0.800 | 0.53 | 0/302 | 49.2 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (c26): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 218 | 0.02 | 0.15 |
| 0.1-0.2 | 68 | 0.15 | 0.59 |
| 0.2-0.3 | 11 | 0.25 | 0.55 |
| 0.3-0.4 | 5 | 0.35 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0393 [-0.1771, +0.0783]
- lineament_between_candidate_and_nearest_well: +0.0081 [-0.0343, +0.1157]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**c26 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0011 [-0.0378, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0077 [-0.0334, +0.0014]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
