# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.114 | 0.327 | 0.089 | 0.897 | 0.82 | 123/334 | 35.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik38): Brier 0.0275, ECE 0.0226, reservoir fraction 0.058.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 153 | 0.01 | 0.03 |
| 0.1-0.2 | 22 | 0.14 | 0.18 |
| 0.2-0.3 | 7 | 0.25 | 0.29 |
| 0.3-0.4 | 29 | 0.34 | 0.38 |
| 0.4-0.5 | 17 | 0.44 | 0.35 |
| 0.5-0.6 | 27 | 0.53 | 0.19 |
| 0.6-0.7 | 24 | 0.65 | 0.17 |
| 0.7-0.8 | 5 | 0.75 | 0.40 |
| 0.8-0.9 | 11 | 0.84 | 0.91 |
| 0.9-1.0 | 39 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0672 [+0.0354, +0.0855] *
- lineament_between_candidate_and_nearest_well: +0.0187 [-0.0101, +0.0501]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**ik38 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0461 [-0.0253, +0.1270]
- lineament_between_candidate_and_nearest_well: +0.0198 [-0.0065, +0.0406]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
