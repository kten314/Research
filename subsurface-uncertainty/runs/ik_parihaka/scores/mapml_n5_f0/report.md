# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.074 | 0.661 | 0.075 | 0.932 | 0.75 | 65/266 | 9.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapml): Brier 0.0526, ECE 0.0570, reservoir fraction 0.035.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 195 | 0.00 | 0.02 |
| 0.1-0.2 | 3 | 0.17 | 0.67 |
| 0.3-0.4 | 3 | 0.35 | 0.33 |
| 0.4-0.5 | 3 | 0.44 | 1.00 |
| 0.5-0.6 | 9 | 0.55 | 0.89 |
| 0.6-0.7 | 7 | 0.63 | 0.57 |
| 0.8-0.9 | 4 | 0.81 | 0.25 |
| 0.9-1.0 | 42 | 1.00 | 0.83 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0205 [-0.0070, +0.0774]
- lineament_between_candidate_and_nearest_well: -0.0624 [-0.0663, +0.0201]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**ik_mapml minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1141 [-0.0013, +0.2093]
- lineament_between_candidate_and_nearest_well: +0.0194 [-0.0385, +0.0337]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
