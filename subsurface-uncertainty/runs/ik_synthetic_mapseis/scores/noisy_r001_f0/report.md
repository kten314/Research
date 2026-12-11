# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.078 | 1.079 | 0.078 | 0.865 | 0.92 | 13/64 | 2.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.598 | 0.125 | 0.500 | 0.31 | 0/64 | 9.6 | constant = well success rate |
| nearest | 0.160 | 0.500 | 0.090 | 0.679 | 0.69 | 16/64 | 7.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0401, ECE 0.0406, reservoir fraction 0.022.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 51 | 0.00 | 0.08 |
| 0.9-1.0 | 13 | 1.00 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0913 [-0.1512, +0.0000]
- fault_between_candidate_and_nearest_well: +0.0477 [-0.0425, +0.0783]
- imaging_damage: -0.0402 [-0.1433, +0.1049]
- lineament_between_candidate_and_nearest_well: +0.1042 [+0.0000, +0.1834]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0183 [-0.0044, +0.0900]
- fault_between_candidate_and_nearest_well: +0.0535 [-0.1263, +0.0616]
- imaging_damage: -0.0100 [-0.3105, +0.2195]
- lineament_between_candidate_and_nearest_well: -0.0330 [-0.1500, +0.0548]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1096 [-0.1937, -0.0133] *
- fault_between_candidate_and_nearest_well: -0.0058 [-0.0216, +0.2000]
- imaging_damage: -0.0302 [-0.2293, +0.1496]
- lineament_between_candidate_and_nearest_well: +0.1372 [-0.0388, +0.3061]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
