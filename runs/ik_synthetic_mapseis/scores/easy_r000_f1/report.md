# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.516 | 7.124 | 0.516 | 0.438 | 0.38 | 21/64 | 16.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.238 | 0.670 | 0.062 | 0.500 | 1.00 | 0/64 | 14.4 | constant = well success rate |
| nearest | 0.153 | 0.477 | 0.160 | 0.844 | 0.62 | 30/64 | 4.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 24/64 | 0.0 | truth |

Candidates 64, base rate 0.38, oracle payoff 14.4.

Voxel level (ik_mapseis): Brier 0.0408, ECE 0.0409, reservoir fraction 0.025.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 43 | 0.00 | 0.42 |
| 0.9-1.0 | 21 | 1.00 | 0.29 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0520 [-0.1274, +0.1536]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.1712 [-0.1936, -0.0178] *

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0093 [-0.0191, +0.0599]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0166 [-0.0259, +0.0377]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0428 [-0.1724, +0.1116]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.1878 [-0.2126, -0.0051] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
