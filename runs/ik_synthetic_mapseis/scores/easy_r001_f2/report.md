# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.125 | 0.513 | 0.187 | 0.975 | 1.00 | 9/64 | 6.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.219 | 0.631 | 0.062 | 0.500 | 0.54 | 0/64 | 12.0 | constant = well success rate |
| nearest | 0.161 | 0.479 | 0.261 | 0.995 | 1.00 | 5/64 | 9.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 20/64 | 0.0 | truth |

Candidates 64, base rate 0.31, oracle payoff 12.0.

Voxel level (ik_mapseis): Brier 0.0158, ECE 0.0146, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 46 | 0.00 | 0.04 |
| 0.1-0.2 | 2 | 0.16 | 1.00 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |
| 0.3-0.4 | 6 | 0.38 | 1.00 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 5 | 0.51 | 1.00 |
| 0.6-0.7 | 2 | 0.69 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1317 [+0.0000, +0.2062]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0011 [-0.0146, +0.0399]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1579 [+0.0104, +0.1879] *
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0039 [-0.0238, +0.0270]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0261 [-0.0646, +0.0638]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0028 [-0.0038, +0.0430]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
