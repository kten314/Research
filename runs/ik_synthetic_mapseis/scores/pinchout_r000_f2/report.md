# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.131 | 1.569 | 0.149 | 0.786 | 0.69 | 8/64 | 5.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.180 | 0.545 | 0.016 | 0.500 | 0.00 | 0/64 | 9.0 | constant = well success rate |
| nearest | 0.122 | 0.405 | 0.067 | 0.810 | 0.69 | 12/64 | 4.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 15/64 | 0.0 | truth |

Candidates 64, base rate 0.23, oracle payoff 9.0.

Voxel level (ik_mapseis): Brier 0.0332, ECE 0.0334, reservoir fraction 0.021.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 54 | 0.00 | 0.11 |
| 0.3-0.4 | 2 | 0.38 | 1.00 |
| 0.5-0.6 | 3 | 0.56 | 1.00 |
| 0.9-1.0 | 5 | 1.00 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0323 [-0.0777, +0.0553]
- fault_between_candidate_and_nearest_well: +0.0006 [-0.0913, +0.2780]
- imaging_damage: +0.0226 [-0.0835, +0.1513]
- lineament_between_candidate_and_nearest_well: +0.0516 [+0.0000, +0.0835]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0091 [-0.0207, +0.0981]
- fault_between_candidate_and_nearest_well: +0.0794 [-0.0031, +0.1677]
- imaging_damage: -0.0896 [-0.1532, +0.0473]
- lineament_between_candidate_and_nearest_well: +0.0704 [-0.0024, +0.1060]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.1039, -0.0027] *
- fault_between_candidate_and_nearest_well: -0.0788 [-0.2220, +0.2550]
- imaging_damage: +0.1122 [-0.0001, +0.1927]
- lineament_between_candidate_and_nearest_well: -0.0188 [-0.0326, +0.0174]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
