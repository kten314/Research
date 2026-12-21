# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.196 | 0.578 | 0.077 | 0.569 | 0.39 | 68/334 | 53.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik40): Brier 0.0517, ECE 0.0312, reservoir fraction 0.058.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 9 | 0.06 | 0.00 |
| 0.1-0.2 | 58 | 0.17 | 0.22 |
| 0.2-0.3 | 72 | 0.25 | 0.26 |
| 0.3-0.4 | 127 | 0.34 | 0.23 |
| 0.4-0.5 | 39 | 0.44 | 0.44 |
| 0.5-0.6 | 27 | 0.52 | 0.30 |
| 0.6-0.7 | 2 | 0.66 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0086 [-0.0695, +0.0230]
- lineament_between_candidate_and_nearest_well: -0.0043 [-0.0086, +0.0240]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**ik40 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0106 [-0.0358, -0.0020] *
- lineament_between_candidate_and_nearest_well: -0.0022 [-0.0049, +0.0108]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
