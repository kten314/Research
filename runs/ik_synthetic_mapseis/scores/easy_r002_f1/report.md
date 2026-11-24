# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.205 | 1.276 | 0.194 | 0.760 | 0.62 | 14/64 | 8.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.219 | 0.630 | 0.062 | 0.500 | 0.08 | 0/64 | 12.0 | constant = well success rate |
| nearest | 0.157 | 0.494 | 0.148 | 0.835 | 0.69 | 25/64 | 6.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 20/64 | 0.0 | truth |

Candidates 64, base rate 0.31, oracle payoff 12.0.

Voxel level (ik_mapseis): Brier 0.0417, ECE 0.0432, reservoir fraction 0.024.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 34 | 0.01 | 0.15 |
| 0.1-0.2 | 5 | 0.16 | 0.40 |
| 0.2-0.3 | 6 | 0.25 | 0.50 |
| 0.3-0.4 | 5 | 0.35 | 0.20 |
| 0.6-0.7 | 2 | 0.62 | 1.00 |
| 0.7-0.8 | 4 | 0.75 | 0.50 |
| 0.8-0.9 | 3 | 0.88 | 0.33 |
| 0.9-1.0 | 5 | 0.97 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0931 [-0.1340, +0.0527]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0883 [-0.1341, +0.0697]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0230 [+0.0077, +0.0688] *
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0444 [-0.0548, -0.0128] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1162 [-0.1742, +0.0286]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.0772, +0.0825]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
