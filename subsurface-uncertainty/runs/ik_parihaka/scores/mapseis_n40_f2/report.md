# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.086 | 0.460 | 0.105 | 0.955 | 0.78 | 111/273 | 17.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapseis): Brier 0.0576, ECE 0.0633, reservoir fraction 0.035.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 140 | 0.00 | 0.00 |
| 0.1-0.2 | 10 | 0.15 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 5 | 0.34 | 0.00 |
| 0.4-0.5 | 30 | 0.44 | 0.13 |
| 0.5-0.6 | 8 | 0.50 | 0.88 |
| 0.6-0.7 | 3 | 0.67 | 1.00 |
| 0.7-0.8 | 16 | 0.75 | 0.69 |
| 0.8-0.9 | 12 | 0.83 | 0.58 |
| 0.9-1.0 | 42 | 0.99 | 0.83 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0512 [+0.0000, +0.1039]
- lineament_between_candidate_and_nearest_well: +0.0103 [-0.0008, +0.0194]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**ik_mapseis minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0351 [-0.0031, +0.0829]
- lineament_between_candidate_and_nearest_well: +0.0169 [-0.0088, +0.0403]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
