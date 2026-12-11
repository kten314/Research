# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.167 | 0.527 | 0.123 | 0.827 | 0.65 | 19/302 | 39.8 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (c26): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 125 | 0.04 | 0.05 |
| 0.1-0.2 | 111 | 0.15 | 0.30 |
| 0.2-0.3 | 20 | 0.25 | 0.45 |
| 0.3-0.4 | 27 | 0.34 | 0.63 |
| 0.4-0.5 | 10 | 0.44 | 0.80 |
| 0.5-0.6 | 8 | 0.52 | 1.00 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0381 [-0.0007, +0.1446]
- lineament_between_candidate_and_nearest_well: -0.0117 [-0.0643, +0.0363]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**c26 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0185 [-0.0033, +0.0642]
- lineament_between_candidate_and_nearest_well: +0.0194 [-0.0114, +0.0388]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
