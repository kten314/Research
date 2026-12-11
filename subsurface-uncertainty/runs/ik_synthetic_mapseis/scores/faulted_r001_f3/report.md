# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.203 | 1.085 | 0.225 | 0.906 | 1.00 | 0/64 | 9.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.191 | 0.572 | 0.062 | 0.500 | 0.00 | 0/64 | 9.6 | constant = well success rate |
| nearest | 0.120 | 0.404 | 0.139 | 0.867 | 0.85 | 10/64 | 3.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0324, ECE 0.0331, reservoir fraction 0.021.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 54 | 0.00 | 0.11 |
| 0.1-0.2 | 9 | 0.13 | 1.00 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0778 [-0.0596, +0.1508]
- fault_between_candidate_and_nearest_well: -0.1170 [-0.2888, +0.0000]
- imaging_damage: +0.0116 [-0.1823, +0.1401]
- lineament_between_candidate_and_nearest_well: -0.0007 [-0.1838, +0.1096]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0461 [-0.0084, +0.0876]
- fault_between_candidate_and_nearest_well: -0.0313 [-0.1017, +0.0000]
- imaging_damage: -0.0366 [-0.1716, +0.0003]
- lineament_between_candidate_and_nearest_well: -0.0320 [-0.1354, +0.0099]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0317 [-0.0512, +0.0679]
- fault_between_candidate_and_nearest_well: -0.0857 [-0.1959, +0.0001]
- imaging_damage: +0.0482 [-0.0125, +0.1581]
- lineament_between_candidate_and_nearest_well: +0.0313 [-0.0484, +0.1303]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
