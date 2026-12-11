# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.207 | 1.096 | 0.241 | 0.839 | 0.68 | 163/338 | 43.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapblk): Brier 0.0642, ECE 0.0696, reservoir fraction 0.037.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 78 | 0.01 | 0.05 |
| 0.1-0.2 | 37 | 0.17 | 0.03 |
| 0.2-0.3 | 18 | 0.25 | 0.00 |
| 0.3-0.4 | 42 | 0.35 | 0.10 |
| 0.4-0.5 | 27 | 0.44 | 0.26 |
| 0.5-0.6 | 22 | 0.54 | 0.41 |
| 0.6-0.7 | 20 | 0.66 | 0.25 |
| 0.7-0.8 | 6 | 0.75 | 0.00 |
| 0.8-0.9 | 17 | 0.86 | 0.06 |
| 0.9-1.0 | 71 | 0.99 | 0.66 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1350 [-0.0116, +0.2254]
- lineament_between_candidate_and_nearest_well: -0.0204 [-0.0670, +0.0216]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**ik_mapblk minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1495 [+0.0065, +0.2813] *
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0727, +0.0123]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
