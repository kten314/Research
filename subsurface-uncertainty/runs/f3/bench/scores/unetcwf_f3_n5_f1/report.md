# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.084 | 0.253 | 0.064 | 0.958 | 0.87 | 126/334 | 18.6 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (unetcwf_f3): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 192 | 0.02 | 0.01 |
| 0.1-0.2 | 10 | 0.13 | 0.10 |
| 0.2-0.3 | 4 | 0.27 | 0.25 |
| 0.3-0.4 | 2 | 0.38 | 0.00 |
| 0.4-0.5 | 9 | 0.44 | 0.44 |
| 0.5-0.6 | 16 | 0.55 | 0.56 |
| 0.6-0.7 | 14 | 0.65 | 0.29 |
| 0.7-0.8 | 14 | 0.75 | 0.43 |
| 0.8-0.9 | 14 | 0.84 | 0.43 |
| 0.9-1.0 | 59 | 0.96 | 0.93 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0116 [-0.1232, +0.0182]
- lineament_between_candidate_and_nearest_well: +0.0108 [+0.0032, +0.0240] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**unetcwf_f3 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0135 [-0.0830, +0.0130]
- lineament_between_candidate_and_nearest_well: +0.0128 [-0.0039, +0.0199]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
