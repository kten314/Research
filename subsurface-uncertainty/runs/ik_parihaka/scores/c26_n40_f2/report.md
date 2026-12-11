# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.072 | 0.242 | 0.072 | 0.961 | 0.84 | 90/273 | 9.2 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (c26): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 126 | 0.02 | 0.00 |
| 0.1-0.2 | 30 | 0.15 | 0.00 |
| 0.2-0.3 | 10 | 0.25 | 0.00 |
| 0.3-0.4 | 17 | 0.34 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.25 |
| 0.5-0.6 | 5 | 0.53 | 0.80 |
| 0.6-0.7 | 11 | 0.65 | 0.64 |
| 0.7-0.8 | 30 | 0.75 | 0.70 |
| 0.8-0.9 | 39 | 0.83 | 0.85 |
| 0.9-1.0 | 1 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0363 [-0.0024, +0.0879]
- lineament_between_candidate_and_nearest_well: +0.0100 [-0.0049, +0.0166]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**c26 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0201 [-0.0029, +0.0664]
- lineament_between_candidate_and_nearest_well: +0.0166 [-0.0032, +0.0362]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
