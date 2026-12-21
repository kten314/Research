# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.200 | 0.584 | 0.165 | 0.683 | 0.35 | 139/273 | 44.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs39): Brier 0.0618, ECE 0.0784, reservoir fraction 0.035.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 1 | 0.06 | 0.00 |
| 0.1-0.2 | 25 | 0.16 | 0.00 |
| 0.2-0.3 | 27 | 0.25 | 0.11 |
| 0.3-0.4 | 81 | 0.35 | 0.16 |
| 0.4-0.5 | 44 | 0.44 | 0.41 |
| 0.5-0.6 | 66 | 0.52 | 0.32 |
| 0.6-0.7 | 25 | 0.66 | 0.44 |
| 0.7-0.8 | 4 | 0.75 | 0.25 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0185 [-0.0424, +0.0266]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0248, +0.0029]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**ccs39 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0544 [-0.0975, +0.0264]
- lineament_between_candidate_and_nearest_well: -0.0253 [-0.0664, +0.0055]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
