# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.125 | 1.213 | 0.128 | 0.887 | 0.85 | 16/64 | 5.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.689 | 0.141 | 0.500 | 1.00 | 0/64 | 12.6 | constant = well success rate |
| nearest | 0.225 | 0.654 | 0.211 | 0.772 | 0.77 | 7/64 | 11.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 21/64 | 0.0 | truth |

Candidates 64, base rate 0.33, oracle payoff 12.6.

Voxel level (ik_mapseis): Brier 0.0317, ECE 0.0317, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 43 | 0.00 | 0.09 |
| 0.1-0.2 | 1 | 0.19 | 1.00 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |
| 0.3-0.4 | 3 | 0.35 | 0.33 |
| 0.5-0.6 | 1 | 0.56 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.9-1.0 | 14 | 1.00 | 0.86 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0575 [+0.0145, +0.1894] *
- fault_between_candidate_and_nearest_well: -0.0476 [-0.0642, +0.0064]
- imaging_damage: +0.0131 [-0.3246, +0.8257]
- lineament_between_candidate_and_nearest_well: -0.0335 [-0.0606, +0.0142]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0256 [-0.0248, +0.1351]
- fault_between_candidate_and_nearest_well: -0.0452 [-0.0824, +0.0482]
- imaging_damage: -0.1199 [-0.2785, +0.8693]
- lineament_between_candidate_and_nearest_well: +0.0526 [-0.0013, +0.0868]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0319 [-0.0003, +0.0845]
- fault_between_candidate_and_nearest_well: -0.0024 [-0.0721, +0.0212]
- imaging_damage: +0.1330 [-0.3246, +0.2073]
- lineament_between_candidate_and_nearest_well: -0.0861 [-0.1295, -0.0150] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
