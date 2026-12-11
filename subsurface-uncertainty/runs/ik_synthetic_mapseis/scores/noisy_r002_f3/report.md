# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.120 | 1.029 | 0.169 | 0.901 | 1.00 | 13/64 | 4.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.221 | 0.633 | 0.016 | 0.500 | 0.00 | 0/64 | 12.6 | constant = well success rate |
| nearest | 0.210 | 0.620 | 0.106 | 0.600 | 0.54 | 15/64 | 10.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 21/64 | 0.0 | truth |

Candidates 64, base rate 0.33, oracle payoff 12.6.

Voxel level (ik_mapseis): Brier 0.0257, ECE 0.0260, reservoir fraction 0.022.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 46 | 0.00 | 0.09 |
| 0.2-0.3 | 3 | 0.25 | 0.67 |
| 0.3-0.4 | 2 | 0.31 | 1.00 |
| 0.5-0.6 | 2 | 0.56 | 1.00 |
| 0.6-0.7 | 8 | 0.63 | 1.00 |
| 0.8-0.9 | 2 | 0.81 | 1.00 |
| 0.9-1.0 | 1 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0614 [-0.1502, -0.0186] *
- fault_between_candidate_and_nearest_well: -0.0840 [-0.2605, +0.0001]
- imaging_damage: +0.0570 [-0.0912, +0.6340]
- lineament_between_candidate_and_nearest_well: +0.0105 [-0.1398, +0.0837]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0065 [-0.0590, +0.0329]
- fault_between_candidate_and_nearest_well: -0.1628 [-0.3550, -0.0017] *
- imaging_damage: +0.1569 [-0.0706, +0.7698]
- lineament_between_candidate_and_nearest_well: -0.0013 [-0.0925, +0.0822]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0679 [-0.1183, -0.0227] *
- fault_between_candidate_and_nearest_well: +0.0788 [-0.0015, +0.0945]
- imaging_damage: -0.0998 [-0.1868, +0.0157]
- lineament_between_candidate_and_nearest_well: +0.0117 [-0.0473, +0.0187]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
