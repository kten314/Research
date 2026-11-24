# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.291 | 3.052 | 0.295 | 0.648 | 0.62 | 6/64 | 12.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.689 | 0.141 | 0.500 | 0.23 | 0/64 | 12.6 | constant = well success rate |
| nearest | 0.224 | 0.670 | 0.165 | 0.615 | 0.62 | 5/64 | 10.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 21/64 | 0.0 | truth |

Candidates 64, base rate 0.33, oracle payoff 12.6.

Voxel level (ik_mapseis): Brier 0.0278, ECE 0.0280, reservoir fraction 0.022.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 51 | 0.00 | 0.25 |
| 0.1-0.2 | 4 | 0.16 | 0.50 |
| 0.2-0.3 | 3 | 0.25 | 1.00 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 1 | 0.56 | 1.00 |
| 0.8-0.9 | 2 | 0.88 | 0.50 |
| 0.9-1.0 | 1 | 1.00 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0455 [+0.0230, +0.1350] *
- fault_between_candidate_and_nearest_well: -0.0329 [-0.1860, +0.2212]
- imaging_damage: +0.1543 [-0.0609, +0.2380]
- lineament_between_candidate_and_nearest_well: -0.1522 [-0.3459, -0.0306] *

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0326 [+0.0178, +0.0853] *
- fault_between_candidate_and_nearest_well: -0.0784 [-0.1471, +0.0963]
- imaging_damage: +0.1365 [-0.0120, +0.2368]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1653, +0.0352]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0130 [-0.0049, +0.0671]
- fault_between_candidate_and_nearest_well: +0.0456 [-0.0384, +0.2023]
- imaging_damage: +0.0179 [-0.0519, +0.0253]
- lineament_between_candidate_and_nearest_well: -0.1085 [-0.1964, -0.0292] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
