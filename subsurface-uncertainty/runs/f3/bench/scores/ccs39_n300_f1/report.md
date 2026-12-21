# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.085 | 0.320 | 0.050 | 0.923 | 0.85 | 86/334 | 22.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs39): Brier 0.0264, ECE 0.0224, reservoir fraction 0.058.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 169 | 0.01 | 0.03 |
| 0.1-0.2 | 31 | 0.15 | 0.23 |
| 0.2-0.3 | 19 | 0.25 | 0.21 |
| 0.3-0.4 | 29 | 0.34 | 0.24 |
| 0.4-0.5 | 12 | 0.44 | 0.33 |
| 0.5-0.6 | 14 | 0.54 | 0.29 |
| 0.6-0.7 | 6 | 0.66 | 0.50 |
| 0.7-0.8 | 6 | 0.75 | 0.83 |
| 0.8-0.9 | 1 | 0.88 | 1.00 |
| 0.9-1.0 | 47 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0380 [+0.0025, +0.0568] *
- lineament_between_candidate_and_nearest_well: +0.0202 [-0.0075, +0.0601]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**ccs39 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0169 [-0.0380, +0.0568]
- lineament_between_candidate_and_nearest_well: +0.0212 [-0.0040, +0.0408]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
