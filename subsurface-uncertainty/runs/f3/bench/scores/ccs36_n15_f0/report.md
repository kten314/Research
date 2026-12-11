# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.186 | 0.813 | 0.206 | 0.865 | 0.72 | 178/338 | 52.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs36): Brier 0.0497, ECE 0.0527, reservoir fraction 0.037.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 112 | 0.01 | 0.01 |
| 0.1-0.2 | 11 | 0.14 | 0.18 |
| 0.2-0.3 | 9 | 0.25 | 0.22 |
| 0.3-0.4 | 28 | 0.34 | 0.25 |
| 0.4-0.5 | 20 | 0.44 | 0.05 |
| 0.5-0.6 | 39 | 0.52 | 0.18 |
| 0.6-0.7 | 24 | 0.65 | 0.08 |
| 0.7-0.8 | 14 | 0.75 | 0.14 |
| 0.8-0.9 | 18 | 0.84 | 0.33 |
| 0.9-1.0 | 63 | 0.99 | 0.76 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1063 [+0.0371, +0.1898] *
- lineament_between_candidate_and_nearest_well: -0.0284 [-0.0665, +0.0030]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**ccs36 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1208 [+0.0297, +0.2227] *
- lineament_between_candidate_and_nearest_well: -0.0291 [-0.0684, -0.0022] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
