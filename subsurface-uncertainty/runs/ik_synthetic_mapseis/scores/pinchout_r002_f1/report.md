# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.187 | 2.062 | 0.201 | 0.738 | 0.85 | 5/64 | 8.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.227 | 0.646 | 0.156 | 0.500 | 0.46 | 64/64 | 18.4 | constant = well success rate |
| nearest | 0.136 | 0.449 | 0.191 | 0.935 | 0.77 | 27/64 | 3.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 18/64 | 0.0 | truth |

Candidates 64, base rate 0.28, oracle payoff 10.8.

Voxel level (ik_mapseis): Brier 0.0404, ECE 0.0403, reservoir fraction 0.022.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 54 | 0.00 | 0.17 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |
| 0.3-0.4 | 4 | 0.33 | 1.00 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.6-0.7 | 1 | 0.69 | 1.00 |
| 0.9-1.0 | 2 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0264 [+0.0000, +0.0629]
- fault_between_candidate_and_nearest_well: +0.0519 [+0.0000, +0.0822]
- imaging_damage: +0.2317 [+0.0000, +0.2555]
- lineament_between_candidate_and_nearest_well: -0.0292 [-0.0686, +0.0216]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0329 [+0.0100, +0.0425] *
- fault_between_candidate_and_nearest_well: +0.0446 [-0.0564, +0.0953]
- imaging_damage: +0.0038 [-0.0170, +0.0783]
- lineament_between_candidate_and_nearest_well: +0.0034 [-0.0096, +0.0082]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0280, +0.0529]
- fault_between_candidate_and_nearest_well: +0.0074 [-0.0826, +0.1339]
- imaging_damage: +0.2279 [+0.0060, +0.2725] *
- lineament_between_candidate_and_nearest_well: -0.0326 [-0.0682, +0.0309]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
