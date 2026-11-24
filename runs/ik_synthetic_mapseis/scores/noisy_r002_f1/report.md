# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.184 | 2.232 | 0.194 | 0.620 | 0.46 | 4/64 | 7.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.174 | 0.535 | 0.109 | 0.500 | 0.31 | 0/64 | 7.8 | constant = well success rate |
| nearest | 0.150 | 0.474 | 0.034 | 0.646 | 0.38 | 8/64 | 7.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 13/64 | 0.0 | truth |

Candidates 64, base rate 0.20, oracle payoff 7.8.

Voxel level (ik_mapseis): Brier 0.0388, ECE 0.0402, reservoir fraction 0.021.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 57 | 0.00 | 0.16 |
| 0.3-0.4 | 3 | 0.38 | 0.67 |
| 0.5-0.6 | 2 | 0.53 | 1.00 |
| 0.6-0.7 | 1 | 0.62 | 0.00 |
| 0.9-1.0 | 1 | 1.00 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0456 [-0.1597, +0.0438]
- fault_between_candidate_and_nearest_well: -0.0313 [-0.2537, +0.0609]
- imaging_damage: -0.1113 [-1.1412, -0.0346] *
- lineament_between_candidate_and_nearest_well: +0.0604 [-0.0071, +0.3623]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0016 [-0.0750, +0.0416]
- fault_between_candidate_and_nearest_well: -0.0277 [-0.0755, +0.0241]
- imaging_damage: -0.0730 [-0.4889, -0.0237] *
- lineament_between_candidate_and_nearest_well: +0.0378 [-0.0009, +0.0775]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0471 [-0.1424, +0.0188]
- fault_between_candidate_and_nearest_well: -0.0036 [-0.1778, +0.0368]
- imaging_damage: -0.0383 [-0.6523, -0.0109] *
- lineament_between_candidate_and_nearest_well: +0.0226 [-0.0287, +0.3021]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
