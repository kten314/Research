# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.062 | 0.512 | 0.071 | 0.960 | 1.00 | 22/64 | 2.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.318 | 1.038 | 0.297 | 0.500 | 1.00 | 0/64 | 13.8 | constant = well success rate |
| nearest | 0.172 | 0.500 | 0.197 | 0.942 | 0.92 | 9/64 | 9.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 23/64 | 0.0 | truth |

Candidates 64, base rate 0.36, oracle payoff 13.8.

Voxel level (ik_mapseis): Brier 0.0372, ECE 0.0369, reservoir fraction 0.024.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 39 | 0.00 | 0.03 |
| 0.1-0.2 | 2 | 0.16 | 0.50 |
| 0.3-0.4 | 1 | 0.31 | 1.00 |
| 0.5-0.6 | 1 | 0.50 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.9-1.0 | 20 | 1.00 | 0.95 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0328 [-0.0026, +0.0625]
- fault_between_candidate_and_nearest_well: -0.0080 [-0.0830, +0.0864]
- imaging_damage: -0.0140 [-0.1631, +0.0338]
- lineament_between_candidate_and_nearest_well: +0.0273 [-0.0176, +0.0901]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0542 [-0.0030, +0.1326]
- fault_between_candidate_and_nearest_well: -0.0213 [-0.1130, +0.0870]
- imaging_damage: -0.1240 [-0.1783, -0.0001] *
- lineament_between_candidate_and_nearest_well: +0.0671 [+0.0000, +0.0965] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0214 [-0.1352, +0.0655]
- fault_between_candidate_and_nearest_well: +0.0133 [-0.1700, +0.1994]
- imaging_damage: +0.1101 [-0.1630, +0.2081]
- lineament_between_candidate_and_nearest_well: -0.0398 [-0.0870, +0.0116]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
