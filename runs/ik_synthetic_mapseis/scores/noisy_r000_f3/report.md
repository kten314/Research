# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.196 | 2.269 | 0.190 | 0.820 | 0.62 | 27/64 | 6.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.598 | 0.125 | 0.500 | 0.77 | 0/64 | 9.6 | constant = well success rate |
| nearest | 0.196 | 0.572 | 0.200 | 0.762 | 0.46 | 43/64 | 10.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0383, ECE 0.0383, reservoir fraction 0.025.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 36 | 0.00 | 0.06 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.5-0.6 | 3 | 0.50 | 0.33 |
| 0.6-0.7 | 4 | 0.66 | 0.50 |
| 0.8-0.9 | 1 | 0.81 | 0.00 |
| 0.9-1.0 | 19 | 1.00 | 0.58 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0744 [-0.0694, +0.2158]
- fault_between_candidate_and_nearest_well: -0.0322 [-0.1180, +0.0396]
- imaging_damage: -0.1235 [-0.1800, +0.0985]
- lineament_between_candidate_and_nearest_well: -0.0566 [-0.1149, -0.0005] *

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0212 [-0.0472, +0.0661]
- fault_between_candidate_and_nearest_well: +0.0180 [-0.1186, +0.0474]
- imaging_damage: -0.0265 [-0.0695, +0.1498]
- lineament_between_candidate_and_nearest_well: -0.0024 [-0.0333, +0.0101]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0532 [-0.0725, +0.2449]
- fault_between_candidate_and_nearest_well: -0.0502 [-0.1563, +0.1126]
- imaging_damage: -0.0970 [-0.1690, -0.0133] *
- lineament_between_candidate_and_nearest_well: -0.0543 [-0.1164, +0.0030]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
