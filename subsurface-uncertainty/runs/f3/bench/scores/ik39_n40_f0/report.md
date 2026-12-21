# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.155 | 0.525 | 0.131 | 0.801 | 0.60 | 121/338 | 40.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik39): Brier 0.0342, ECE 0.0334, reservoir fraction 0.037.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 121 | 0.02 | 0.06 |
| 0.1-0.2 | 41 | 0.16 | 0.24 |
| 0.2-0.3 | 21 | 0.25 | 0.05 |
| 0.3-0.4 | 34 | 0.34 | 0.15 |
| 0.4-0.5 | 14 | 0.44 | 0.14 |
| 0.5-0.6 | 35 | 0.53 | 0.34 |
| 0.6-0.7 | 28 | 0.66 | 0.43 |
| 0.7-0.8 | 14 | 0.75 | 0.64 |
| 0.8-0.9 | 21 | 0.84 | 0.62 |
| 0.9-1.0 | 9 | 0.98 | 0.78 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0291 [-0.0368, +0.1405]
- lineament_between_candidate_and_nearest_well: +0.0160 [-0.0130, +0.0321]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**ik39 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0367 [-0.0204, +0.1893]
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0262, +0.0088]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
