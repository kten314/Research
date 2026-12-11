# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.156 | 0.980 | 0.170 | 0.881 | 0.85 | 11/64 | 6.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.277 | 0.911 | 0.250 | 0.500 | 0.77 | 0/64 | 12.0 | constant = well success rate |
| nearest | 0.228 | 0.737 | 0.236 | 0.798 | 0.92 | 1/64 | 11.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 20/64 | 0.0 | truth |

Candidates 64, base rate 0.31, oracle payoff 12.0.

Voxel level (ik_mapseis): Brier 0.0280, ECE 0.0278, reservoir fraction 0.025.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 46 | 0.01 | 0.15 |
| 0.1-0.2 | 4 | 0.16 | 0.25 |
| 0.2-0.3 | 2 | 0.25 | 1.00 |
| 0.3-0.4 | 1 | 0.38 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.6-0.7 | 2 | 0.66 | 1.00 |
| 0.9-1.0 | 8 | 1.00 | 0.88 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0539 [-0.0395, +0.1704]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0912 [-0.0129, +0.1591]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0206 [-0.2112, +0.2065]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.1318 [+0.0000, +0.1985] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [-0.0525, +0.1731]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0405 [-0.0557, +0.0117]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
