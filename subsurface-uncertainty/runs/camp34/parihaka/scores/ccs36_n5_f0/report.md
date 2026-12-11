# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.116 | 0.584 | 0.133 | 0.895 | 0.81 | 116/266 | 30.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.204 | 0.599 | 0.182 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.204 | 0.600 | 0.247 | 0.309 | 0.32 | 20/266 | 25.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs36): Brier 0.0594, ECE 0.0649, reservoir fraction 0.035.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 135 | 0.00 | 0.04 |
| 0.1-0.2 | 2 | 0.12 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.36 | 0.09 |
| 0.4-0.5 | 25 | 0.44 | 0.04 |
| 0.5-0.6 | 30 | 0.54 | 0.17 |
| 0.6-0.7 | 25 | 0.66 | 0.56 |
| 0.7-0.8 | 7 | 0.75 | 0.57 |
| 0.8-0.9 | 18 | 0.84 | 0.89 |
| 0.9-1.0 | 11 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0482 [-0.0764, +0.0340]
- lineament_between_candidate_and_nearest_well: +0.0076 [-0.0252, +0.0283]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0599 [-0.0923, +0.0008]
- lineament_between_candidate_and_nearest_well: -0.0073 [-0.0113, +0.0402]

**ccs36 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0118 [-0.0765, +0.1202]
- lineament_between_candidate_and_nearest_well: +0.0149 [-0.0257, +0.0238]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
