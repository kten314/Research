# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.188 | 2.594 | 0.190 | 0.805 | 0.92 | 26/64 | 5.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.270 | 0.758 | 0.188 | 0.500 | 0.00 | 0/64 | 14.4 | constant = well success rate |
| nearest | 0.207 | 0.631 | 0.186 | 0.696 | 0.92 | 13/64 | 7.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 24/64 | 0.0 | truth |

Candidates 64, base rate 0.38, oracle payoff 14.4.

Voxel level (ik_mapseis): Brier 0.0388, ECE 0.0391, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 38 | 0.00 | 0.13 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |
| 0.9-1.0 | 25 | 1.00 | 0.72 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0227 [-0.0803, +0.0443]
- fault_between_candidate_and_nearest_well: -0.0594 [-0.1084, +0.0042]
- imaging_damage: +0.0212 [-0.2262, +0.1785]
- lineament_between_candidate_and_nearest_well: -0.0294 [-0.1128, +0.0183]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0193 [-0.0849, +0.1458]
- fault_between_candidate_and_nearest_well: +0.0412 [-0.0463, +0.1145]
- imaging_damage: +0.0666 [-0.0402, +0.2133]
- lineament_between_candidate_and_nearest_well: -0.0284 [-0.1606, +0.0307]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0420 [-0.1773, +0.0823]
- fault_between_candidate_and_nearest_well: -0.1006 [-0.2040, +0.0006]
- imaging_damage: -0.0454 [-0.4091, +0.0604]
- lineament_between_candidate_and_nearest_well: -0.0009 [-0.0161, +0.0830]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
