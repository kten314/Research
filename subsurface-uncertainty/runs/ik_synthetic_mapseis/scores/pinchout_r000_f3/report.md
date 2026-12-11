# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.191 | 1.739 | 0.166 | 0.742 | 0.46 | 18/64 | 7.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.172 | 0.528 | 0.031 | 0.500 | 0.23 | 0/64 | 8.4 | constant = well success rate |
| nearest | 0.173 | 0.543 | 0.092 | 0.446 | 0.23 | 6/64 | 7.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 14/64 | 0.0 | truth |

Candidates 64, base rate 0.22, oracle payoff 8.4.

Voxel level (ik_mapseis): Brier 0.0334, ECE 0.0337, reservoir fraction 0.022.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 38 | 0.00 | 0.08 |
| 0.1-0.2 | 3 | 0.19 | 0.33 |
| 0.2-0.3 | 3 | 0.25 | 0.67 |
| 0.3-0.4 | 2 | 0.34 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 4 | 0.50 | 0.50 |
| 0.6-0.7 | 6 | 0.66 | 0.67 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.9-1.0 | 6 | 1.00 | 0.33 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0242 [-0.1362, +0.0865]
- fault_between_candidate_and_nearest_well: +0.1217 [-0.0585, +0.1666]
- imaging_damage: -0.0025 [-0.1646, +0.1184]
- lineament_between_candidate_and_nearest_well: -0.0650 [-0.1754, +0.0818]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0185 [-0.0496, +0.1372]
- fault_between_candidate_and_nearest_well: +0.0258 [-0.2745, +0.0726]
- imaging_damage: +0.1505 [-0.0050, +0.3233]
- lineament_between_candidate_and_nearest_well: -0.0449 [-0.1442, +0.0351]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0427 [-0.1172, -0.0113] *
- fault_between_candidate_and_nearest_well: +0.0958 [+0.0001, +0.3292] *
- imaging_damage: -0.1530 [-0.3381, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0201 [-0.0476, +0.1353]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
