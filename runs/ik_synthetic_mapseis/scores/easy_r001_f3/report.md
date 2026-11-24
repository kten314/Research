# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.132 | 1.080 | 0.146 | 0.843 | 0.77 | 11/64 | 5.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.597 | 0.031 | 0.500 | 0.38 | 0/64 | 10.8 | constant = well success rate |
| nearest | 0.231 | 0.664 | 0.157 | 0.457 | 0.23 | 13/64 | 13.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 18/64 | 0.0 | truth |

Candidates 64, base rate 0.28, oracle payoff 10.8.

Voxel level (ik_mapseis): Brier 0.0447, ECE 0.0464, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 48 | 0.01 | 0.15 |
| 0.1-0.2 | 2 | 0.19 | 0.50 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.38 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 2 | 0.81 | 0.50 |
| 0.9-1.0 | 8 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0090 [-0.1540, +0.1361]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0298 [-0.0479, +0.0337]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0183 [-0.1785, +0.1091]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0270 [-0.0796, +0.0952]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0273 [-0.0003, +0.0484]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0028 [-0.0643, +0.0482]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
