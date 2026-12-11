# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.155 | 1.012 | 0.180 | 0.870 | 0.69 | 141/338 | 34.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapseisblk): Brier 0.0439, ECE 0.0475, reservoir fraction 0.037.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 103 | 0.01 | 0.04 |
| 0.1-0.2 | 36 | 0.17 | 0.03 |
| 0.2-0.3 | 17 | 0.25 | 0.00 |
| 0.3-0.4 | 41 | 0.36 | 0.10 |
| 0.4-0.5 | 27 | 0.44 | 0.22 |
| 0.5-0.6 | 22 | 0.53 | 0.41 |
| 0.6-0.7 | 22 | 0.66 | 0.27 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 6 | 0.86 | 0.17 |
| 0.9-1.0 | 63 | 1.00 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0833 [-0.0182, +0.1582]
- lineament_between_candidate_and_nearest_well: -0.0227 [-0.0663, +0.0204]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**ik_mapseisblk minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0978 [-0.0001, +0.2089]
- lineament_between_candidate_and_nearest_well: -0.0234 [-0.0703, +0.0120]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
