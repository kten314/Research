# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.058 | 0.202 | 0.096 | 0.982 | 0.97 | 92/290 | 11.8 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (c26): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 121 | 0.01 | 0.00 |
| 0.1-0.2 | 44 | 0.16 | 0.02 |
| 0.2-0.3 | 14 | 0.25 | 0.00 |
| 0.3-0.4 | 19 | 0.35 | 0.11 |
| 0.4-0.5 | 13 | 0.44 | 0.23 |
| 0.5-0.6 | 21 | 0.53 | 0.38 |
| 0.6-0.7 | 11 | 0.65 | 0.91 |
| 0.7-0.8 | 5 | 0.75 | 0.80 |
| 0.8-0.9 | 17 | 0.84 | 1.00 |
| 0.9-1.0 | 25 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0157 [+0.0056, +0.0218] *
- lineament_between_candidate_and_nearest_well: -0.0409 [-0.0489, +0.0038]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**c26 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0050 [-0.0593, +0.0201]
- lineament_between_candidate_and_nearest_well: +0.0029 [-0.0580, +0.0637]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
