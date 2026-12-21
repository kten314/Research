# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.078 | 0.273 | 0.060 | 0.941 | 0.90 | 63/334 | 18.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs40): Brier 0.0221, ECE 0.0129, reservoir fraction 0.058.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 203 | 0.01 | 0.04 |
| 0.1-0.2 | 35 | 0.15 | 0.34 |
| 0.2-0.3 | 13 | 0.25 | 0.23 |
| 0.3-0.4 | 20 | 0.33 | 0.25 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 6 | 0.52 | 0.83 |
| 0.6-0.7 | 6 | 0.64 | 0.83 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 5 | 0.86 | 1.00 |
| 0.9-1.0 | 41 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0555, +0.0661]
- lineament_between_candidate_and_nearest_well: +0.0170 [-0.0148, +0.0749]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**ccs40 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0023 [-0.0383, +0.0436]
- lineament_between_candidate_and_nearest_well: +0.0180 [-0.0112, +0.0387]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
