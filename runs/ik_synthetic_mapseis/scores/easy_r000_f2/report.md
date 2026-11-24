# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.208 | 2.296 | 0.229 | 0.722 | 1.00 | 3/64 | 9.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.227 | 0.681 | 0.156 | 0.500 | 0.92 | 0/64 | 10.8 | constant = well success rate |
| nearest | 0.177 | 0.527 | 0.149 | 0.806 | 0.85 | 2/64 | 9.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 18/64 | 0.0 | truth |

Candidates 64, base rate 0.28, oracle payoff 10.8.

Voxel level (ik_mapseis): Brier 0.0408, ECE 0.0423, reservoir fraction 0.025.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 56 | 0.00 | 0.18 |
| 0.1-0.2 | 2 | 0.12 | 1.00 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |
| 0.3-0.4 | 2 | 0.34 | 1.00 |
| 0.5-0.6 | 1 | 0.50 | 1.00 |
| 0.6-0.7 | 1 | 0.69 | 1.00 |
| 0.9-1.0 | 1 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0678 [-0.1158, +0.3242]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0089 [-0.0951, +0.0253]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0356 [-0.0896, +0.1946]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0326 [-0.0188, +0.0527]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0322 [-0.0262, +0.1296]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.1004, +0.0034]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
