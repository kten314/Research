# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.163 | 0.489 | 0.127 | 0.743 | 0.38 | 13/64 | 8.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.582 | 0.156 | 0.500 | 0.31 | 0/64 | 8.4 | constant = well success rate |
| nearest | 0.132 | 0.433 | 0.203 | 0.878 | 0.54 | 20/64 | 4.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 14/64 | 0.0 | truth |

Candidates 64, base rate 0.22, oracle payoff 8.4.

Voxel level (ik_mapseis): Brier 0.0299, ECE 0.0305, reservoir fraction 0.021.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 7 | 0.05 | 0.00 |
| 0.1-0.2 | 7 | 0.15 | 0.00 |
| 0.2-0.3 | 17 | 0.25 | 0.12 |
| 0.3-0.4 | 20 | 0.34 | 0.35 |
| 0.4-0.5 | 6 | 0.44 | 0.67 |
| 0.5-0.6 | 7 | 0.54 | 0.14 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0181 [-0.0262, +0.0364]
- fault_between_candidate_and_nearest_well: +0.0478 [-0.0068, +0.0927]
- imaging_damage: +0.0314 [-0.5189, +0.0710]
- lineament_between_candidate_and_nearest_well: +0.0132 [-0.0543, +0.0487]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0385 [-0.0040, +0.0656]
- fault_between_candidate_and_nearest_well: +0.0524 [-0.0235, +0.0990]
- imaging_damage: +0.0043 [-0.4864, +0.0316]
- lineament_between_candidate_and_nearest_well: +0.0052 [-0.0306, +0.0385]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0204 [-0.0726, -0.0054] *
- fault_between_candidate_and_nearest_well: -0.0046 [-0.0874, +0.0802]
- imaging_damage: +0.0271 [-0.2102, +0.2259]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0677, +0.0636]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
