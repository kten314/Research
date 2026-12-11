# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.164 | 0.651 | 0.055 | 0.693 | 0.31 | 11/64 | 9.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.582 | 0.156 | 0.500 | 0.31 | 0/64 | 8.4 | constant = well success rate |
| nearest | 0.132 | 0.433 | 0.203 | 0.878 | 0.54 | 20/64 | 4.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 14/64 | 0.0 | truth |

Candidates 64, base rate 0.22, oracle payoff 8.4.

Voxel level (ik_mapseis): Brier 0.0298, ECE 0.0308, reservoir fraction 0.021.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 17 | 0.01 | 0.06 |
| 0.1-0.2 | 6 | 0.17 | 0.17 |
| 0.2-0.3 | 9 | 0.25 | 0.22 |
| 0.3-0.4 | 21 | 0.33 | 0.33 |
| 0.4-0.5 | 4 | 0.44 | 0.25 |
| 0.5-0.6 | 7 | 0.52 | 0.29 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0314 [-0.0331, +0.0545]
- fault_between_candidate_and_nearest_well: +0.0441 [-0.0080, +0.1239]
- imaging_damage: +0.0511 [-6001.7012, +0.3183]
- lineament_between_candidate_and_nearest_well: +0.0248 [-0.0310, +0.0377]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0410 [-0.0020, +0.0652]
- fault_between_candidate_and_nearest_well: +0.0488 [-0.0182, +0.0748]
- imaging_damage: +0.0163 [-2642.8396, +0.1005]
- lineament_between_candidate_and_nearest_well: -0.0033 [-0.0566, +0.0313]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0096 [-0.0397, +0.0024]
- fault_between_candidate_and_nearest_well: -0.0047 [-0.0674, +0.0947]
- imaging_damage: +0.0349 [-3728.3714, +0.3817]
- lineament_between_candidate_and_nearest_well: +0.0281 [-0.0405, +0.0652]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
