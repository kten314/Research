# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.137 | 0.882 | 0.192 | 0.921 | 1.00 | 7/64 | 7.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.279 | 0.752 | 0.266 | 0.500 | 0.00 | 64/64 | 18.0 | constant = well success rate |
| nearest | 0.175 | 0.541 | 0.253 | 0.836 | 0.62 | 35/64 | 9.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 19/64 | 0.0 | truth |

Candidates 64, base rate 0.30, oracle payoff 11.4.

Voxel level (ik_mapseis): Brier 0.0277, ECE 0.0273, reservoir fraction 0.022.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 48 | 0.00 | 0.06 |
| 0.1-0.2 | 1 | 0.19 | 1.00 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |
| 0.3-0.4 | 7 | 0.32 | 1.00 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 3 | 0.52 | 1.00 |
| 0.6-0.7 | 3 | 0.67 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0103 [-0.0376, +0.1200]
- fault_between_candidate_and_nearest_well: -0.0512 [-0.2023, +0.1366]
- imaging_damage: +0.0562 [-0.1280, +0.1755]
- lineament_between_candidate_and_nearest_well: +0.1038 [+0.0000, +0.1684]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0219 [-0.0097, +0.0525]
- fault_between_candidate_and_nearest_well: +0.0383 [-0.0566, +0.1224]
- imaging_damage: +0.0401 [-0.0106, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0107 [-0.0846, +0.0612]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0322 [-0.0861, +0.1297]
- fault_between_candidate_and_nearest_well: -0.0895 [-0.1628, +0.0285]
- imaging_damage: +0.0161 [-0.1416, +0.1712]
- lineament_between_candidate_and_nearest_well: +0.0931 [-0.0000, +0.1475]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
