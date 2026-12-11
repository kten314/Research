# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.181 | 0.552 | 0.078 | 0.553 | 0.29 | 33/338 | 46.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs36): Brier 0.0401, ECE 0.0350, reservoir fraction 0.037.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 23 | 0.05 | 0.17 |
| 0.1-0.2 | 121 | 0.16 | 0.21 |
| 0.2-0.3 | 66 | 0.25 | 0.23 |
| 0.3-0.4 | 95 | 0.34 | 0.20 |
| 0.4-0.5 | 21 | 0.44 | 0.38 |
| 0.5-0.6 | 11 | 0.53 | 0.45 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0004 [-0.0582, +0.0852]
- lineament_between_candidate_and_nearest_well: +0.0244 [-0.0134, +0.0773]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**ccs36 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0385 [+0.0007, +0.0631] *
- lineament_between_candidate_and_nearest_well: -0.0303 [-0.0530, -0.0153] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
