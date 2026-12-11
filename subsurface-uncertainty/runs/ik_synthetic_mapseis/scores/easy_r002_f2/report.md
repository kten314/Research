# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.047 | 0.480 | 0.062 | 0.945 | 1.00 | 17/64 | 1.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.219 | 0.631 | 0.062 | 0.500 | 0.08 | 0/64 | 12.0 | constant = well success rate |
| nearest | 0.137 | 0.437 | 0.157 | 0.876 | 0.85 | 16/64 | 5.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 20/64 | 0.0 | truth |

Candidates 64, base rate 0.31, oracle payoff 12.0.

Voxel level (ik_mapseis): Brier 0.0269, ECE 0.0271, reservoir fraction 0.022.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 44 | 0.00 | 0.05 |
| 0.1-0.2 | 1 | 0.19 | 1.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.5-0.6 | 1 | 0.56 | 1.00 |
| 0.8-0.9 | 2 | 0.88 | 1.00 |
| 0.9-1.0 | 14 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0106 [-0.0989, +0.0127]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0191 [-0.0041, +0.0670]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [-0.0519, +0.0856]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0433 [+0.0129, +0.0800] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0202 [-0.1068, +0.0392]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0242 [-0.0828, +0.0541]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
