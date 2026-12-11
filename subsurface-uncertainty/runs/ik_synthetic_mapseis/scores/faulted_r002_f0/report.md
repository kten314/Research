# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.206 | 2.292 | 0.234 | 0.822 | 0.77 | 32/64 | 7.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.215 | 0.621 | 0.000 | 0.500 | 0.00 | 0/64 | 12.0 | constant = well success rate |
| nearest | 0.151 | 0.482 | 0.132 | 0.758 | 0.85 | 14/64 | 5.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 20/64 | 0.0 | truth |

Candidates 64, base rate 0.31, oracle payoff 12.0.

Voxel level (ik_mapseis): Brier 0.0324, ECE 0.0327, reservoir fraction 0.022.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 32 | 0.00 | 0.09 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 1 | 0.50 | 0.00 |
| 0.6-0.7 | 3 | 0.62 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 3 | 0.83 | 0.33 |
| 0.9-1.0 | 22 | 1.00 | 0.68 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0138 [-0.1256, +0.0637]
- fault_between_candidate_and_nearest_well: +0.0184 [-465.3675, +0.1231]
- imaging_damage: -0.0429 [-0.2703, +1079.5882]
- lineament_between_candidate_and_nearest_well: +0.0114 [-0.0798, +0.0904]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0120 [-0.0683, +0.0523]
- fault_between_candidate_and_nearest_well: -0.0224 [-0.0365, +63.9670]
- imaging_damage: +0.0129 [-148.5671, +0.0657]
- lineament_between_candidate_and_nearest_well: +0.0089 [-0.0334, +0.0877]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0018 [-0.0759, +0.0689]
- fault_between_candidate_and_nearest_well: +0.0408 [-529.3345, +0.1531]
- imaging_damage: -0.0558 [-0.2730, +1228.1553]
- lineament_between_candidate_and_nearest_well: +0.0025 [-0.1379, +0.0672]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
