# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.125 | 1.727 | 0.125 | 0.771 | 0.69 | 10/64 | 4.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.598 | 0.125 | 0.500 | 0.31 | 0/64 | 9.6 | constant = well success rate |
| nearest | 0.160 | 0.500 | 0.090 | 0.679 | 0.69 | 16/64 | 7.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0401, ECE 0.0406, reservoir fraction 0.022.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 54 | 0.00 | 0.13 |
| 0.9-1.0 | 10 | 1.00 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0656 [-0.1481, +0.0000]
- fault_between_candidate_and_nearest_well: +0.0639 [-0.4882, +0.0640]
- imaging_damage: -0.0020 [-0.0020, +0.4292]
- lineament_between_candidate_and_nearest_well: +0.0611 [-0.0020, +0.2442]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0039, +0.0794]
- fault_between_candidate_and_nearest_well: +0.0521 [-0.0858, +0.0645]
- imaging_damage: +0.0105 [-0.0385, +0.2072]
- lineament_between_candidate_and_nearest_well: -0.0429 [-0.1406, +0.0285]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0852 [-0.1596, -0.0139] *
- fault_between_candidate_and_nearest_well: +0.0118 [-0.4065, +0.0118]
- imaging_damage: -0.0125 [-0.0319, +0.2238]
- lineament_between_candidate_and_nearest_well: +0.1041 [+0.0176, +0.3127] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
