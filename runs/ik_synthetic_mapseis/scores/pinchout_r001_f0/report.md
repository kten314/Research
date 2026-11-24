# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.109 | 0.646 | 0.109 | 0.845 | 0.54 | 0/64 | 5.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.133 | 0.442 | 0.109 | 0.500 | 0.23 | 0/64 | 5.4 | constant = well success rate |
| nearest | 0.107 | 0.360 | 0.141 | 0.875 | 0.38 | 19/64 | 6.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 0.69 | 9/64 | 0.0 | truth |

Candidates 64, base rate 0.14, oracle payoff 5.4.

Voxel level (ik_mapseis): Brier 0.0231, ECE 0.0234, reservoir fraction 0.017.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 54 | 0.00 | 0.06 |
| 0.1-0.2 | 10 | 0.19 | 0.60 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0247 [+0.0000, +0.0505]
- fault_between_candidate_and_nearest_well: -0.1564 [-0.2118, +0.0000]
- imaging_damage: +0.2650 [+0.0000, +0.3428]
- lineament_between_candidate_and_nearest_well: -0.0329 [-0.1316, +0.0020]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0112 [-0.0031, +0.0184]
- fault_between_candidate_and_nearest_well: +0.0222 [-0.0083, +0.0753]
- imaging_damage: +0.0908 [-0.0102, +0.1041]
- lineament_between_candidate_and_nearest_well: -0.0037 [-0.0217, -0.0002] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0135 [-0.0093, +0.0397]
- fault_between_candidate_and_nearest_well: -0.1785 [-0.2141, +0.0083]
- imaging_damage: +0.1742 [-0.0545, +0.2387]
- lineament_between_candidate_and_nearest_well: -0.0291 [-0.1205, +0.0237]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
