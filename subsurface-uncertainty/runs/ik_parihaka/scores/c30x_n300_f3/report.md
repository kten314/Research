# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.094 | 0.305 | 0.095 | 0.945 | 0.78 | 94/302 | 16.8 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (c26): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 130 | 0.05 | 0.00 |
| 0.1-0.2 | 50 | 0.15 | 0.04 |
| 0.2-0.3 | 8 | 0.25 | 0.38 |
| 0.3-0.4 | 20 | 0.35 | 0.35 |
| 0.4-0.5 | 24 | 0.44 | 0.58 |
| 0.5-0.6 | 33 | 0.53 | 0.76 |
| 0.6-0.7 | 21 | 0.65 | 0.71 |
| 0.7-0.8 | 8 | 0.75 | 1.00 |
| 0.8-0.9 | 8 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0088 [-0.0153, +0.0786]
- lineament_between_candidate_and_nearest_well: -0.0223 [-0.0539, +0.0070]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**c26 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0067 [-0.0370, +0.0476]
- lineament_between_candidate_and_nearest_well: +0.0194 [+0.0000, +0.0361] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
