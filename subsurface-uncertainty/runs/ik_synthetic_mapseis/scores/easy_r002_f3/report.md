# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.317 | 4.334 | 0.326 | 0.633 | 0.62 | 9/64 | 11.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.273 | 0.751 | 0.172 | 0.500 | 0.00 | 0/64 | 16.2 | constant = well success rate |
| nearest | 0.186 | 0.542 | 0.268 | 0.919 | 0.85 | 15/64 | 10.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 27/64 | 0.0 | truth |

Candidates 64, base rate 0.42, oracle payoff 16.2.

Voxel level (ik_mapseis): Brier 0.0377, ECE 0.0378, reservoir fraction 0.026.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 55 | 0.00 | 0.35 |
| 0.5-0.6 | 1 | 0.56 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |
| 0.9-1.0 | 6 | 1.00 | 0.83 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2078 [-0.0023, +0.4211]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0350 [-0.0896, +0.1742]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1075 [+0.0105, +0.1981] *
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0066 [-0.0285, +0.0453]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1003 [-0.0128, +0.2230]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0284 [-0.0611, +0.1493]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
