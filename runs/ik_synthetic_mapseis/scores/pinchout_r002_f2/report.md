# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.203 | 2.806 | 0.203 | 0.688 | 0.69 | 10/64 | 7.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.609 | 0.016 | 0.500 | 0.15 | 0/64 | 11.4 | constant = well success rate |
| nearest | 0.165 | 0.515 | 0.146 | 0.705 | 0.77 | 17/64 | 7.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 19/64 | 0.0 | truth |

Candidates 64, base rate 0.30, oracle payoff 11.4.

Voxel level (ik_mapseis): Brier 0.0278, ECE 0.0278, reservoir fraction 0.022.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 54 | 0.00 | 0.20 |
| 0.9-1.0 | 10 | 1.00 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0689 [-0.1743, +0.0000]
- fault_between_candidate_and_nearest_well: +0.1219 [-261.7837, +0.1460]
- imaging_damage: +0.0208 [-0.1101, +1161.6553]
- lineament_between_candidate_and_nearest_well: +0.0106 [-0.0510, +0.1761]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0061 [-0.0047, +0.0132]
- fault_between_candidate_and_nearest_well: +0.0079 [-34.2969, +0.0096]
- imaging_damage: +0.1425 [-0.0161, +152.0916]
- lineament_between_candidate_and_nearest_well: -0.0089 [-0.0136, +0.0119]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0751 [-0.1832, -0.0132] *
- fault_between_candidate_and_nearest_well: +0.1140 [-227.4868, +0.1378]
- imaging_damage: -0.1217 [-0.2232, +1009.5638]
- lineament_between_candidate_and_nearest_well: +0.0195 [-0.0483, +0.1849]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
