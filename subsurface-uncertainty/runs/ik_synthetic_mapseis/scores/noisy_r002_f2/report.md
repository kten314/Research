# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.182 | 1.354 | 0.224 | 0.815 | 0.85 | 3/64 | 10.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.197 | 0.584 | 0.047 | 0.500 | 0.00 | 0/64 | 10.2 | constant = well success rate |
| nearest | 0.149 | 0.470 | 0.051 | 0.755 | 0.62 | 15/64 | 6.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 17/64 | 0.0 | truth |

Candidates 64, base rate 0.27, oracle payoff 10.2.

Voxel level (ik_mapseis): Brier 0.0297, ECE 0.0297, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 51 | 0.00 | 0.12 |
| 0.1-0.2 | 2 | 0.16 | 1.00 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |
| 0.3-0.4 | 7 | 0.32 | 1.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0167 [-0.0477, +0.1371]
- fault_between_candidate_and_nearest_well: +0.0925 [+0.0218, +0.1556] *
- imaging_damage: -0.0645 [-0.1985, +0.1691]
- lineament_between_candidate_and_nearest_well: -0.0647 [-0.1200, -0.0076] *

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0018 [-0.0268, +0.0595]
- fault_between_candidate_and_nearest_well: +0.0107 [-0.0720, +0.0532]
- imaging_damage: -0.0486 [-0.1370, +0.1096]
- lineament_between_candidate_and_nearest_well: +0.0253 [-0.0649, +0.1250]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0148 [-0.0207, +0.0787]
- fault_between_candidate_and_nearest_well: +0.0817 [+0.0068, +0.1516] *
- imaging_damage: -0.0159 [-0.0615, +0.0986]
- lineament_between_candidate_and_nearest_well: -0.0900 [-0.1919, -0.0117] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
