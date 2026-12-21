# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.187 | 0.554 | 0.140 | 0.717 | 0.36 | 122/273 | 42.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs40): Brier 0.0521, ECE 0.0695, reservoir fraction 0.035.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 4 | 0.06 | 0.00 |
| 0.1-0.2 | 29 | 0.16 | 0.00 |
| 0.2-0.3 | 38 | 0.25 | 0.11 |
| 0.3-0.4 | 80 | 0.35 | 0.20 |
| 0.4-0.5 | 41 | 0.44 | 0.37 |
| 0.5-0.6 | 61 | 0.52 | 0.36 |
| 0.6-0.7 | 17 | 0.64 | 0.59 |
| 0.7-0.8 | 3 | 0.75 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0274 [-0.0550, +0.0224]
- lineament_between_candidate_and_nearest_well: -0.0140 [-0.0267, +0.0053]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**ccs40 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0633 [-0.1087, +0.0237]
- lineament_between_candidate_and_nearest_well: -0.0251 [-0.0722, +0.0079]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
