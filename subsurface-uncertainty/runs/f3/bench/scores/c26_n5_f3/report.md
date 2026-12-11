# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.101 | 0.324 | 0.163 | 0.960 | 1.00 | 143/330 | 24.4 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (c26): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 42 | 0.05 | 0.00 |
| 0.1-0.2 | 91 | 0.15 | 0.02 |
| 0.2-0.3 | 19 | 0.25 | 0.05 |
| 0.3-0.4 | 35 | 0.35 | 0.09 |
| 0.4-0.5 | 11 | 0.44 | 0.09 |
| 0.5-0.6 | 20 | 0.54 | 0.25 |
| 0.6-0.7 | 18 | 0.66 | 0.17 |
| 0.7-0.8 | 9 | 0.75 | 0.44 |
| 0.8-0.9 | 20 | 0.85 | 0.65 |
| 0.9-1.0 | 65 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0099 [-0.1345, +0.1310]
- lineament_between_candidate_and_nearest_well: -0.0054 [-0.0410, +0.0384]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**c26 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1727 [-0.0203, +0.2745]
- lineament_between_candidate_and_nearest_well: +0.0088 [-0.0383, +0.0924]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
