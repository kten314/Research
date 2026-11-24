# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.130 | 0.701 | 0.176 | 0.877 | 0.77 | 26/64 | 7.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.598 | 0.125 | 0.500 | 0.77 | 0/64 | 9.6 | constant = well success rate |
| nearest | 0.196 | 0.572 | 0.200 | 0.762 | 0.46 | 43/64 | 10.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0359, ECE 0.0355, reservoir fraction 0.025.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 29 | 0.00 | 0.03 |
| 0.1-0.2 | 4 | 0.16 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 3 | 0.31 | 0.67 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 8 | 0.54 | 0.12 |
| 0.6-0.7 | 4 | 0.64 | 0.25 |
| 0.7-0.8 | 2 | 0.75 | 0.00 |
| 0.8-0.9 | 1 | 0.88 | 1.00 |
| 0.9-1.0 | 10 | 1.00 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0546 [+0.0065, +0.1010] *
- fault_between_candidate_and_nearest_well: +0.0159 [-0.0275, +0.0388]
- imaging_damage: -0.1059 [-0.1477, -0.0773] *
- lineament_between_candidate_and_nearest_well: -0.0265 [-0.0533, +0.0028]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0408 [-0.0427, +0.0666]
- fault_between_candidate_and_nearest_well: +0.0230 [-0.1176, +0.0457]
- imaging_damage: -0.0358 [-0.0777, +0.0275]
- lineament_between_candidate_and_nearest_well: -0.0496 [-0.0785, +0.0071]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0138 [-0.0330, +0.1310]
- fault_between_candidate_and_nearest_well: -0.0071 [-0.0317, +0.0901]
- imaging_damage: -0.0701 [-0.1754, -0.0229] *
- lineament_between_candidate_and_nearest_well: +0.0231 [-0.0604, +0.0552]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
