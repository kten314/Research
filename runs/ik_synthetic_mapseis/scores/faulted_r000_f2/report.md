# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.172 | 2.375 | 0.172 | 0.787 | 1.00 | 18/64 | 5.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.328 | 4.533 | 0.328 | 0.500 | 1.00 | 0/64 | 12.6 | constant = well success rate |
| nearest | 0.328 | 4.533 | 0.328 | 0.500 | 1.00 | 0/64 | 12.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 21/64 | 0.0 | truth |

Candidates 64, base rate 0.33, oracle payoff 12.6.

Voxel level (ik_mapseis): Brier 0.0296, ECE 0.0296, reservoir fraction 0.024.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 46 | 0.00 | 0.15 |
| 0.9-1.0 | 18 | 1.00 | 0.78 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0790 [-0.0415, +0.2346]
- fault_between_candidate_and_nearest_well: -0.0424 [-0.1009, +0.0213]
- imaging_damage: -0.0084 [-0.1887, +0.1646]
- lineament_between_candidate_and_nearest_well: -0.0227 [-0.0797, +0.0352]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0188, +0.0670]
- fault_between_candidate_and_nearest_well: +0.0191 [-0.0893, +0.0191]
- imaging_damage: -0.3154 [-0.4542, +0.2048]
- lineament_between_candidate_and_nearest_well: +0.0465 [-0.1156, +0.1825]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0935 [-0.0644, +0.2346]
- fault_between_candidate_and_nearest_well: -0.0615 [-0.1027, +0.0528]
- imaging_damage: +0.3070 [-0.1735, +0.4970]
- lineament_between_candidate_and_nearest_well: -0.0692 [-0.1994, +0.1086]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
