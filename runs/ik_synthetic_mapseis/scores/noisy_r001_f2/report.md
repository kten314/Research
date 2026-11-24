# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.156 | 2.159 | 0.156 | 0.667 | 0.38 | 5/64 | 6.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.221 | 0.634 | 0.203 | 0.500 | 0.23 | 64/64 | 19.6 | constant = well success rate |
| nearest | 0.165 | 0.511 | 0.163 | 0.795 | 0.62 | 19/64 | 6.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 15/64 | 0.0 | truth |

Candidates 64, base rate 0.23, oracle payoff 9.0.

Voxel level (ik_mapseis): Brier 0.0282, ECE 0.0282, reservoir fraction 0.021.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 59 | 0.00 | 0.17 |
| 0.9-1.0 | 5 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0389 [-0.0692, +0.1483]
- fault_between_candidate_and_nearest_well: -0.0736 [-0.1759, +0.1326]
- imaging_damage: +0.1327 [-6.4997, +0.2700]
- lineament_between_candidate_and_nearest_well: -0.0279 [-0.1517, +0.0685]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0248 [-0.0079, +0.0762]
- fault_between_candidate_and_nearest_well: -0.0343 [-0.0926, +0.0388]
- imaging_damage: +0.0537 [-1.8212, +0.1151]
- lineament_between_candidate_and_nearest_well: +0.0179 [-0.0275, +0.0913]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0141 [-0.0689, +0.0836]
- fault_between_candidate_and_nearest_well: -0.0393 [-0.0909, +0.1863]
- imaging_damage: +0.0790 [-4.6786, +0.1289]
- lineament_between_candidate_and_nearest_well: -0.0458 [-0.1544, -0.0006] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
