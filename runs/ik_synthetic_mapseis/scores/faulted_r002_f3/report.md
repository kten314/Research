# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.234 | 3.238 | 0.234 | 0.666 | 0.62 | 11/64 | 8.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.230 | 0.666 | 0.125 | 0.500 | 0.00 | 0/64 | 12.0 | constant = well success rate |
| nearest | 0.140 | 0.441 | 0.113 | 0.866 | 1.00 | 11/64 | 5.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 20/64 | 0.0 | truth |

Candidates 64, base rate 0.31, oracle payoff 12.0.

Voxel level (ik_mapseis): Brier 0.0287, ECE 0.0287, reservoir fraction 0.022.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 53 | 0.00 | 0.23 |
| 0.9-1.0 | 11 | 1.00 | 0.73 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0265 [-0.1552, +0.0093]
- fault_between_candidate_and_nearest_well: +0.0133 [-0.2071, +0.1352]
- imaging_damage: -0.0444 [-0.0603, +1.0053]
- lineament_between_candidate_and_nearest_well: +0.0304 [-0.0439, +0.2024]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0315 [-0.0318, +0.0910]
- fault_between_candidate_and_nearest_well: +0.0496 [-0.0050, +0.1245]
- imaging_damage: -0.0307 [-0.7384, +0.2247]
- lineament_between_candidate_and_nearest_well: -0.0191 [-0.0677, +0.0303]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0580 [-0.1783, +0.0064]
- fault_between_candidate_and_nearest_well: -0.0362 [-0.2410, +0.0726]
- imaging_damage: -0.0137 [-0.2247, +1.0845]
- lineament_between_candidate_and_nearest_well: +0.0496 [-0.0130, +0.2328]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
