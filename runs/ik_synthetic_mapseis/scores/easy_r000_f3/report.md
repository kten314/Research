# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.094 | 1.295 | 0.094 | 0.875 | 0.92 | 16/64 | 3.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.379 | 0.966 | 0.438 | 0.500 | 0.77 | 64/64 | 19.2 | constant = well success rate |
| nearest | 0.341 | 0.908 | 0.370 | 0.581 | 0.46 | 58/64 | 18.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0440, ECE 0.0442, reservoir fraction 0.024.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 48 | 0.00 | 0.06 |
| 0.9-1.0 | 16 | 1.00 | 0.81 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0800 [-0.1398, -0.0124] *
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0553 [-0.0392, +0.1071]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0273 [-0.0509, +0.0615]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0221 [-0.0147, +0.0698]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1073 [-0.1597, -0.0368] *
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0333 [-0.0550, +0.1158]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
