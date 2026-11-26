# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.124 | 0.475 | 0.150 | 0.908 | 0.76 | 114/338 | 24.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapml): Brier 0.0452, ECE 0.0491, reservoir fraction 0.037.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 19 | 0.05 | 0.00 |
| 0.1-0.2 | 80 | 0.17 | 0.01 |
| 0.2-0.3 | 57 | 0.25 | 0.04 |
| 0.3-0.4 | 68 | 0.34 | 0.10 |
| 0.4-0.5 | 24 | 0.44 | 0.33 |
| 0.5-0.6 | 28 | 0.52 | 0.50 |
| 0.6-0.7 | 14 | 0.67 | 0.50 |
| 0.7-0.8 | 10 | 0.75 | 0.80 |
| 0.8-0.9 | 21 | 0.85 | 0.81 |
| 0.9-1.0 | 17 | 0.97 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0111 [-0.0390, +0.0238]
- lineament_between_candidate_and_nearest_well: +0.0211 [+0.0064, +0.0445] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**ik_mapml minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0034 [-0.0335, +0.0540]
- lineament_between_candidate_and_nearest_well: +0.0204 [+0.0044, +0.0346] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
