# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.093 | 0.377 | 0.091 | 0.942 | 0.76 | 103/273 | 14.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs37): Brier 0.0615, ECE 0.0662, reservoir fraction 0.035.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 126 | 0.01 | 0.00 |
| 0.1-0.2 | 15 | 0.14 | 0.00 |
| 0.2-0.3 | 12 | 0.25 | 0.00 |
| 0.3-0.4 | 17 | 0.34 | 0.00 |
| 0.4-0.5 | 9 | 0.44 | 0.11 |
| 0.5-0.6 | 15 | 0.52 | 0.47 |
| 0.6-0.7 | 11 | 0.68 | 0.73 |
| 0.7-0.8 | 8 | 0.75 | 0.75 |
| 0.8-0.9 | 34 | 0.85 | 0.74 |
| 0.9-1.0 | 26 | 0.95 | 0.77 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0510 [-0.0247, +0.1206]
- lineament_between_candidate_and_nearest_well: -0.0173 [-0.0294, +0.0231]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ccs37 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0090, +0.1087]
- lineament_between_candidate_and_nearest_well: +0.0038 [-0.0027, +0.0303]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
