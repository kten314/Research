# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.151 | 0.577 | 0.137 | 0.877 | 0.65 | 35/302 | 34.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.236 | 0.665 | 0.195 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.204 | 0.811 | 0.68 | 302/302 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs36): Brier 0.0525, ECE 0.0576, reservoir fraction 0.036.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 183 | 0.01 | 0.06 |
| 0.1-0.2 | 43 | 0.15 | 0.51 |
| 0.2-0.3 | 16 | 0.25 | 0.62 |
| 0.3-0.4 | 25 | 0.34 | 0.40 |
| 0.4-0.5 | 15 | 0.44 | 0.67 |
| 0.5-0.6 | 7 | 0.53 | 0.86 |
| 0.6-0.7 | 9 | 0.64 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 2 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0863 [-0.0151, +0.1800]
- lineament_between_candidate_and_nearest_well: -0.0118 [-0.0279, +0.0414]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [+0.0057, +0.0258] *
- lineament_between_candidate_and_nearest_well: -0.0083 [-0.0123, -0.0001] *

**ccs36 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0702 [-0.0223, +0.1542]
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0207, +0.0434]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
