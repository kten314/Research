# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.237 | 0.670 | 0.294 | 0.807 | 0.60 | 252/334 | 66.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs36): Brier 0.0615, ECE 0.0566, reservoir fraction 0.058.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 2 | 0.06 | 0.00 |
| 0.1-0.2 | 12 | 0.18 | 0.00 |
| 0.2-0.3 | 19 | 0.25 | 0.00 |
| 0.3-0.4 | 49 | 0.34 | 0.00 |
| 0.4-0.5 | 27 | 0.44 | 0.11 |
| 0.5-0.6 | 78 | 0.53 | 0.21 |
| 0.6-0.7 | 76 | 0.66 | 0.36 |
| 0.7-0.8 | 28 | 0.75 | 0.43 |
| 0.8-0.9 | 32 | 0.84 | 0.62 |
| 0.9-1.0 | 11 | 0.94 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0263 [-0.0114, +0.0593]
- lineament_between_candidate_and_nearest_well: +0.0109 [-0.0020, +0.0455]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**ccs36 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [-0.0061, +0.1031]
- lineament_between_candidate_and_nearest_well: +0.0130 [-0.0029, +0.0219]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
