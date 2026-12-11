# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.127 | 0.478 | 0.191 | 0.950 | 0.85 | 162/330 | 27.0 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (c26): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 36 | 0.03 | 0.00 |
| 0.1-0.2 | 46 | 0.17 | 0.00 |
| 0.2-0.3 | 25 | 0.25 | 0.00 |
| 0.3-0.4 | 61 | 0.35 | 0.02 |
| 0.4-0.5 | 21 | 0.44 | 0.00 |
| 0.5-0.6 | 13 | 0.55 | 0.00 |
| 0.6-0.7 | 17 | 0.66 | 0.47 |
| 0.7-0.8 | 11 | 0.75 | 0.45 |
| 0.8-0.9 | 69 | 0.85 | 0.81 |
| 0.9-1.0 | 31 | 0.96 | 0.87 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0130 [-0.0444, +0.0634]
- lineament_between_candidate_and_nearest_well: -0.0479 [-0.1209, +0.0154]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**c26 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0604 [-0.1767, +0.2037]
- lineament_between_candidate_and_nearest_well: +0.0091 [-0.1421, +0.1632]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
