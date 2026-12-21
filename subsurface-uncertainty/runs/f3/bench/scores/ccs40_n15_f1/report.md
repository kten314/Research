# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.107 | 0.577 | 0.081 | 0.916 | 0.82 | 103/334 | 23.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs40): Brier 0.0341, ECE 0.0288, reservoir fraction 0.058.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 186 | 0.01 | 0.04 |
| 0.1-0.2 | 23 | 0.15 | 0.09 |
| 0.2-0.3 | 6 | 0.25 | 0.50 |
| 0.3-0.4 | 16 | 0.34 | 0.31 |
| 0.4-0.5 | 7 | 0.44 | 0.43 |
| 0.5-0.6 | 5 | 0.53 | 0.40 |
| 0.6-0.7 | 10 | 0.66 | 0.40 |
| 0.7-0.8 | 6 | 0.75 | 0.17 |
| 0.8-0.9 | 19 | 0.84 | 0.63 |
| 0.9-1.0 | 56 | 0.99 | 0.86 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0414 [-0.1523, +0.0337]
- lineament_between_candidate_and_nearest_well: +0.0194 [+0.0011, +0.0367] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**ccs40 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0447 [-0.1386, +0.0169]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0041, +0.0322]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
