# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.232 | 2.433 | 0.256 | 0.789 | 0.53 | 156/338 | 50.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapssl): Brier 0.0563, ECE 0.0603, reservoir fraction 0.037.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 165 | 0.00 | 0.06 |
| 0.1-0.2 | 4 | 0.19 | 0.25 |
| 0.2-0.3 | 4 | 0.25 | 0.50 |
| 0.3-0.4 | 9 | 0.33 | 0.67 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 28 | 0.50 | 0.07 |
| 0.6-0.7 | 22 | 0.63 | 0.14 |
| 0.7-0.8 | 2 | 0.75 | 0.00 |
| 0.8-0.9 | 2 | 0.88 | 0.00 |
| 0.9-1.0 | 99 | 1.00 | 0.55 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1581 [+0.0465, +0.2886] *
- lineament_between_candidate_and_nearest_well: -0.0304 [-0.0693, -0.0002] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**ik_mapssl minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1727 [+0.0466, +0.3217] *
- lineament_between_candidate_and_nearest_well: -0.0311 [-0.0696, -0.0052] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
