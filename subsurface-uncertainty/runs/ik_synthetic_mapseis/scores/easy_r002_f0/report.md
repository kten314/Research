# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.182 | 1.730 | 0.194 | 0.682 | 0.46 | 11/64 | 7.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.186 | 0.559 | 0.078 | 0.500 | 0.23 | 0/64 | 9.0 | constant = well success rate |
| nearest | 0.194 | 0.572 | 0.065 | 0.533 | 0.23 | 7/64 | 10.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 15/64 | 0.0 | truth |

Candidates 64, base rate 0.23, oracle payoff 9.0.

Voxel level (ik_mapseis): Brier 0.0155, ECE 0.0134, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 49 | 0.00 | 0.18 |
| 0.1-0.2 | 2 | 0.16 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 1 | 0.38 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 8 | 0.56 | 0.38 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0027 [-0.0488, +0.1026]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0221 [-0.1619, +0.0724]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0358 [-0.0189, +0.0878]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0515 [-0.1303, -0.0110] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0331 [-0.0938, +0.0417]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0293 [-0.0320, +0.0932]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
