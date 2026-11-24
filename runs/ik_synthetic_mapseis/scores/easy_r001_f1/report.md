# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.118 | 1.365 | 0.138 | 0.854 | 0.92 | 13/64 | 4.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.279 | 0.752 | 0.266 | 0.500 | 0.08 | 64/64 | 18.0 | constant = well success rate |
| nearest | 0.260 | 0.716 | 0.244 | 0.596 | 0.62 | 37/64 | 15.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 19/64 | 0.0 | truth |

Candidates 64, base rate 0.30, oracle payoff 11.4.

Voxel level (ik_mapseis): Brier 0.0298, ECE 0.0302, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 49 | 0.00 | 0.10 |
| 0.1-0.2 | 1 | 0.19 | 1.00 |
| 0.3-0.4 | 1 | 0.31 | 1.00 |
| 0.5-0.6 | 1 | 0.56 | 1.00 |
| 0.6-0.7 | 2 | 0.69 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.9-1.0 | 9 | 1.00 | 0.89 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0591 [-0.1971, +0.0104]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.1787, +0.0243]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0254 [-0.0702, +0.1188]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0118 [-0.0546, +0.0321]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0845 [-0.2662, +0.0263]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0101 [-0.1240, +0.0346]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
