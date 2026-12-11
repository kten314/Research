# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.111 | 0.560 | 0.098 | 0.884 | 0.75 | 91/273 | 16.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapmlv): Brier 0.0588, ECE 0.0640, reservoir fraction 0.035.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 129 | 0.03 | 0.05 |
| 0.1-0.2 | 50 | 0.14 | 0.02 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.34 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 4 | 0.53 | 0.75 |
| 0.6-0.7 | 11 | 0.66 | 0.36 |
| 0.7-0.8 | 13 | 0.75 | 0.46 |
| 0.8-0.9 | 22 | 0.86 | 0.77 |
| 0.9-1.0 | 39 | 0.96 | 0.74 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0470 [+0.0021, +0.0616] *
- lineament_between_candidate_and_nearest_well: -0.0061 [-0.0276, +0.0025]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**ik_mapmlv minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0309 [-0.0009, +0.0793]
- lineament_between_candidate_and_nearest_well: +0.0005 [-0.0186, +0.0173]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
