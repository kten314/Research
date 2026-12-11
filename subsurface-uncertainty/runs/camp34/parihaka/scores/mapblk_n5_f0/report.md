# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.267 | 0.714 | 0.400 | 0.877 | 0.81 | 253/266 | 78.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.204 | 0.599 | 0.182 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.204 | 0.600 | 0.247 | 0.309 | 0.32 | 20/266 | 25.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapblk): Brier 0.0770, ECE 0.0960, reservoir fraction 0.035.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.3-0.4 | 13 | 0.38 | 0.00 |
| 0.4-0.5 | 7 | 0.44 | 0.00 |
| 0.5-0.6 | 158 | 0.56 | 0.08 |
| 0.6-0.7 | 56 | 0.66 | 0.29 |
| 0.7-0.8 | 2 | 0.75 | 0.50 |
| 0.8-0.9 | 12 | 0.85 | 0.92 |
| 0.9-1.0 | 18 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0854 [-0.0276, +0.1582]
- lineament_between_candidate_and_nearest_well: +0.0115 [-0.0041, +0.0909]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0599 [-0.0923, +0.0008]
- lineament_between_candidate_and_nearest_well: -0.0073 [-0.0113, +0.0402]

**ik_mapblk minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1453 [-0.0277, +0.2466]
- lineament_between_candidate_and_nearest_well: +0.0187 [-0.0047, +0.0507]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
