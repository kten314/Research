# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.008 | 0.025 | 0.019 | 1.000 | 1.00 | 15/64 | 0.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.223 | 0.638 | 0.188 | 0.500 | 0.00 | 64/64 | 19.2 | constant = well success rate |
| nearest | 0.176 | 0.540 | 0.223 | 0.779 | 0.54 | 26/64 | 6.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0156, ECE 0.0152, reservoir fraction 0.018.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 47 | 0.00 | 0.00 |
| 0.1-0.2 | 1 | 0.19 | 0.00 |
| 0.3-0.4 | 1 | 0.38 | 1.00 |
| 0.8-0.9 | 2 | 0.84 | 1.00 |
| 0.9-1.0 | 13 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0042 [-0.0187, +0.0000]
- fault_between_candidate_and_nearest_well: +0.0086 [-0.0006, +0.0122]
- imaging_damage: +0.0127 [-0.0006, +0.0133]
- lineament_between_candidate_and_nearest_well: -0.0028 [-0.0058, +0.0001]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0314 [-0.0859, +0.0291]
- fault_between_candidate_and_nearest_well: +0.0343 [-0.0724, +0.0427]
- imaging_damage: +0.0020 [-0.0676, +0.0346]
- lineament_between_candidate_and_nearest_well: -0.0295 [-0.1002, +0.0147]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0273 [-0.0291, +0.0836]
- fault_between_candidate_and_nearest_well: -0.0256 [-0.0316, +0.0718]
- imaging_damage: +0.0107 [-0.0216, +0.0670]
- lineament_between_candidate_and_nearest_well: +0.0266 [-0.0180, +0.0958]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
