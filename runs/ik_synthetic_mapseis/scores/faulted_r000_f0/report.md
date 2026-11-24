# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.238 | 2.900 | 0.249 | 0.686 | 0.85 | 6/64 | 9.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.312 | 4.317 | 0.312 | 0.500 | 0.92 | 0/64 | 12.0 | constant = well success rate |
| nearest | 0.312 | 4.317 | 0.312 | 0.500 | 0.92 | 0/64 | 12.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 20/64 | 0.0 | truth |

Candidates 64, base rate 0.31, oracle payoff 12.0.

Voxel level (ik_mapseis): Brier 0.0335, ECE 0.0336, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 55 | 0.00 | 0.22 |
| 0.1-0.2 | 2 | 0.12 | 1.00 |
| 0.3-0.4 | 1 | 0.31 | 1.00 |
| 0.5-0.6 | 1 | 0.50 | 1.00 |
| 0.9-1.0 | 5 | 1.00 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0023 [-0.0406, +0.1010]
- fault_between_candidate_and_nearest_well: +0.0915 [-0.0233, +0.1838]
- imaging_damage: -0.0934 [-0.2071, +0.0971]
- lineament_between_candidate_and_nearest_well: +0.0725 [-0.0042, +0.2384]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0014 [-0.0192, +0.1293]
- fault_between_candidate_and_nearest_well: +0.1552 [+0.0000, +0.2613]
- imaging_damage: -0.2101 [-0.3375, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.1037 [+0.0000, +0.1546]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0010 [-0.0589, +0.0280]
- fault_between_candidate_and_nearest_well: -0.0636 [-0.2803, +0.0046]
- imaging_damage: +0.1167 [-0.1226, +0.2421]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.1177, +0.1743]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
