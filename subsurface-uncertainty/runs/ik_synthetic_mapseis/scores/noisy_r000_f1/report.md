# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.120 | 1.364 | 0.126 | 0.825 | 0.85 | 9/64 | 5.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.191 | 0.572 | 0.062 | 0.500 | 0.92 | 0/64 | 9.6 | constant = well success rate |
| nearest | 0.160 | 0.499 | 0.160 | 0.772 | 0.54 | 29/64 | 7.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0418, ECE 0.0430, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 51 | 0.00 | 0.10 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |
| 0.3-0.4 | 3 | 0.38 | 0.67 |
| 0.5-0.6 | 1 | 0.56 | 1.00 |
| 0.9-1.0 | 8 | 1.00 | 0.88 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0169 [-0.0346, +0.1247]
- fault_between_candidate_and_nearest_well: -0.0698 [-0.1719, +0.0210]
- imaging_damage: -0.0381 [-0.4662, +0.0632]
- lineament_between_candidate_and_nearest_well: +0.0556 [-0.0090, +0.0844]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0437 [-0.0807, -0.0001] *
- fault_between_candidate_and_nearest_well: +0.0402 [-0.0679, +0.0919]
- imaging_damage: -0.0024 [-0.0096, +4.6334]
- lineament_between_candidate_and_nearest_well: +0.0411 [+0.0088, +0.0537] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0606 [+0.0086, +0.1766] *
- fault_between_candidate_and_nearest_well: -0.1101 [-0.1765, -0.0156] *
- imaging_damage: -0.0357 [-5.0996, +0.0413]
- lineament_between_candidate_and_nearest_well: +0.0144 [-0.0522, +0.0485]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
