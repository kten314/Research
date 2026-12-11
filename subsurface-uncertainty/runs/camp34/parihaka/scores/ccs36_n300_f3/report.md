# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.093 | 0.488 | 0.078 | 0.948 | 0.87 | 114/302 | 18.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.673 | 0.205 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.210 | 0.613 | 0.293 | 0.851 | 0.83 | 270/302 | 76.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs36): Brier 0.0551, ECE 0.0561, reservoir fraction 0.036.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 164 | 0.00 | 0.01 |
| 0.1-0.2 | 11 | 0.16 | 0.27 |
| 0.2-0.3 | 6 | 0.25 | 0.17 |
| 0.3-0.4 | 7 | 0.33 | 0.14 |
| 0.4-0.5 | 6 | 0.44 | 0.17 |
| 0.5-0.6 | 12 | 0.54 | 0.25 |
| 0.6-0.7 | 13 | 0.66 | 0.54 |
| 0.7-0.8 | 3 | 0.75 | 0.00 |
| 0.8-0.9 | 18 | 0.84 | 0.61 |
| 0.9-1.0 | 62 | 0.98 | 0.87 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0083 [-0.0609, +0.1009]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0343, +0.0301]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [+0.0184, +0.0385] *
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0105, +0.0041]

**ccs36 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0327 [-0.0892, +0.0635]
- lineament_between_candidate_and_nearest_well: +0.0024 [-0.0238, +0.0264]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
