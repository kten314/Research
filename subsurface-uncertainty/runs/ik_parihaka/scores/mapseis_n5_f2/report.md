# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.210 | 0.624 | 0.152 | 0.414 | 0.18 | 44/273 | 49.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapseis): Brier 0.0630, ECE 0.0802, reservoir fraction 0.035.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 9 | 0.06 | 0.44 |
| 0.1-0.2 | 50 | 0.17 | 0.26 |
| 0.2-0.3 | 79 | 0.25 | 0.33 |
| 0.3-0.4 | 91 | 0.34 | 0.18 |
| 0.4-0.5 | 33 | 0.44 | 0.15 |
| 0.5-0.6 | 11 | 0.50 | 0.27 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0863 [-0.1406, +0.0445]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0869, +0.0209]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**ik_mapseis minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1222 [-0.1934, +0.0485]
- lineament_between_candidate_and_nearest_well: -0.0321 [-0.1091, +0.0212]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
