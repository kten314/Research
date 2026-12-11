# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.554 | 6.388 | 0.585 | 0.678 | 0.57 | 280/338 | 82.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapseisblk): Brier 0.1011, ECE 0.1064, reservoir fraction 0.037.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 29 | 0.01 | 0.00 |
| 0.1-0.2 | 8 | 0.15 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.00 |
| 0.3-0.4 | 15 | 0.35 | 0.13 |
| 0.4-0.5 | 5 | 0.44 | 0.00 |
| 0.5-0.6 | 4 | 0.53 | 0.00 |
| 0.6-0.7 | 6 | 0.68 | 0.17 |
| 0.7-0.8 | 8 | 0.75 | 0.12 |
| 0.8-0.9 | 19 | 0.85 | 0.05 |
| 0.9-1.0 | 238 | 1.00 | 0.31 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1189 [+0.0262, +0.2149] *
- lineament_between_candidate_and_nearest_well: -0.0712 [-0.1142, -0.0191] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**ik_mapseisblk minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1578 [-0.0271, +0.2844]
- lineament_between_candidate_and_nearest_well: -0.1258 [-0.2308, -0.0254] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
