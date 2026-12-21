# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.102 | 0.609 | 0.097 | 0.874 | 0.87 | 73/334 | 23.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.303 | 0.801 | 0.333 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.282 | 0.757 | 0.355 | 0.722 | 0.58 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs40): Brier 0.0265, ECE 0.0237, reservoir fraction 0.058.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 212 | 0.01 | 0.10 |
| 0.1-0.2 | 34 | 0.14 | 0.18 |
| 0.2-0.3 | 5 | 0.25 | 0.20 |
| 0.3-0.4 | 10 | 0.34 | 0.00 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 3 | 0.52 | 0.00 |
| 0.6-0.7 | 6 | 0.65 | 0.33 |
| 0.7-0.8 | 3 | 0.75 | 0.33 |
| 0.8-0.9 | 9 | 0.85 | 0.67 |
| 0.9-1.0 | 49 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0338 [-0.0529, +0.0707]
- lineament_between_candidate_and_nearest_well: +0.0035 [-0.0344, +0.0569]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [+0.0164, +0.0475] *
- lineament_between_candidate_and_nearest_well: -0.0076 [-0.0243, -0.0004] *

**ccs40 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0006 [-0.1015, +0.0383]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0226, +0.0685]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
