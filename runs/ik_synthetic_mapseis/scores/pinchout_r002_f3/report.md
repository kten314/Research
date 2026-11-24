# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.111 | 1.517 | 0.114 | 0.802 | 0.62 | 11/64 | 3.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.168 | 0.523 | 0.125 | 0.500 | 0.00 | 0/64 | 7.2 | constant = well success rate |
| nearest | 0.095 | 0.342 | 0.221 | 0.944 | 0.69 | 16/64 | 1.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 0.92 | 12/64 | 0.0 | truth |

Candidates 64, base rate 0.19, oracle payoff 7.2.

Voxel level (ik_mapseis): Brier 0.0344, ECE 0.0344, reservoir fraction 0.021.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 53 | 0.00 | 0.08 |
| 0.6-0.7 | 1 | 0.69 | 1.00 |
| 0.9-1.0 | 10 | 1.00 | 0.70 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0085 [-0.0172, +0.1467]
- fault_between_candidate_and_nearest_well: +0.0641 [-0.1651, +0.0834]
- imaging_damage: -0.0111 [-0.1329, +0.2144]
- lineament_between_candidate_and_nearest_well: -0.0273 [-0.2137, +0.0640]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0047 [-0.0512, +0.0157]
- fault_between_candidate_and_nearest_well: +0.0898 [-0.0131, +0.1413]
- imaging_damage: -0.0259 [-0.0934, -0.0004] *
- lineament_between_candidate_and_nearest_well: +0.0102 [+0.0001, +0.0251] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0132 [-0.0323, +0.1880]
- fault_between_candidate_and_nearest_well: -0.0257 [-0.3063, +0.0111]
- imaging_damage: +0.0148 [-0.1324, +0.2436]
- lineament_between_candidate_and_nearest_well: -0.0375 [-0.2329, +0.0637]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
