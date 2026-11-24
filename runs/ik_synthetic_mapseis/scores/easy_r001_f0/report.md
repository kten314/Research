# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.120 | 1.375 | 0.117 | 0.835 | 0.77 | 14/64 | 4.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.188 | 0.562 | 0.000 | 0.500 | 0.00 | 0/64 | 9.6 | constant = well success rate |
| nearest | 0.149 | 0.455 | 0.216 | 0.891 | 0.54 | 2/64 | 10.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0386, ECE 0.0390, reservoir fraction 0.024.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 49 | 0.00 | 0.08 |
| 0.1-0.2 | 1 | 0.19 | 1.00 |
| 0.6-0.7 | 2 | 0.66 | 1.00 |
| 0.8-0.9 | 6 | 0.83 | 0.83 |
| 0.9-1.0 | 6 | 1.00 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0612 [-0.0526, +0.2176]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0427 [+0.0051, +0.0753] *

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1300 [+0.0119, +0.2282] *
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0216 [+0.0001, +0.0498] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0688 [-0.1246, +0.0202]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0211 [-0.0177, +0.0480]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
