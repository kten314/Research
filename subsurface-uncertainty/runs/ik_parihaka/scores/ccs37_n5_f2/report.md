# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.172 | 0.518 | 0.090 | 0.728 | 0.40 | 87/273 | 40.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs37): Brier 0.0630, ECE 0.0817, reservoir fraction 0.035.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 8 | 0.05 | 0.00 |
| 0.1-0.2 | 52 | 0.16 | 0.04 |
| 0.2-0.3 | 44 | 0.25 | 0.16 |
| 0.3-0.4 | 82 | 0.34 | 0.28 |
| 0.4-0.5 | 37 | 0.44 | 0.35 |
| 0.5-0.6 | 40 | 0.53 | 0.45 |
| 0.6-0.7 | 10 | 0.63 | 0.40 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0344 [-0.0684, +0.0264]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0361, +0.0029]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**ccs37 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0703 [-0.1213, +0.0283]
- lineament_between_candidate_and_nearest_well: -0.0321 [-0.0766, +0.0055]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
