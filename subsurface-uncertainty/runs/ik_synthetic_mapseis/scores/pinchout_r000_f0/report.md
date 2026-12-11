# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.071 | 0.224 | 0.081 | 0.976 | 1.00 | 12/64 | 2.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.598 | 0.125 | 0.500 | 0.00 | 0/64 | 9.6 | constant = well success rate |
| nearest | 0.132 | 0.439 | 0.203 | 0.862 | 0.85 | 14/64 | 3.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0199, ECE 0.0201, reservoir fraction 0.018.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 42 | 0.01 | 0.02 |
| 0.1-0.2 | 6 | 0.15 | 0.17 |
| 0.2-0.3 | 2 | 0.25 | 0.50 |
| 0.3-0.4 | 2 | 0.34 | 0.50 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 4 | 0.53 | 1.00 |
| 0.6-0.7 | 4 | 0.69 | 1.00 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |
| 0.9-1.0 | 2 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0011 [-0.0493, +0.0109]
- fault_between_candidate_and_nearest_well: +0.0643 [-0.0024, +0.0754]
- imaging_damage: +0.0365 [-0.0018, +0.1217]
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0043, +0.0186]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0325 [+0.0060, +0.0512] *
- fault_between_candidate_and_nearest_well: +0.0966 [-0.0260, +0.1274]
- imaging_damage: -0.0214 [-0.0644, +0.0186]
- lineament_between_candidate_and_nearest_well: +0.0047 [+0.0001, +0.0315] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0315 [-0.0681, -0.0200] *
- fault_between_candidate_and_nearest_well: -0.0323 [-0.0786, +0.0248]
- imaging_damage: +0.0579 [-0.0173, +0.1784]
- lineament_between_candidate_and_nearest_well: -0.0030 [-0.0251, +0.0049]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
