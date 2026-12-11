# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.058 | 0.196 | 0.045 | 0.969 | 0.96 | 71/334 | 15.6 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (unetcwf_f3): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 215 | 0.02 | 0.02 |
| 0.1-0.2 | 26 | 0.15 | 0.35 |
| 0.2-0.3 | 12 | 0.23 | 0.17 |
| 0.3-0.4 | 10 | 0.36 | 0.60 |
| 0.4-0.5 | 4 | 0.44 | 0.25 |
| 0.5-0.6 | 3 | 0.55 | 0.33 |
| 0.6-0.7 | 2 | 0.63 | 1.00 |
| 0.7-0.8 | 10 | 0.75 | 0.90 |
| 0.8-0.9 | 1 | 0.85 | 1.00 |
| 0.9-1.0 | 51 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0275 [-0.0123, +0.0665]
- lineament_between_candidate_and_nearest_well: +0.0190 [-0.0007, +0.0434]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**unetcwf_f3 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0064 [-0.0495, +0.0409]
- lineament_between_candidate_and_nearest_well: +0.0200 [-0.0116, +0.0465]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
