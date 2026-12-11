# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | gb35: hgb |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (gb35): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.4-0.5 | 334 | 0.40 | 0.26 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0025 [-0.0461, +0.0190]
- lineament_between_candidate_and_nearest_well: -0.0020 [-0.0037, +0.0268]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**gb35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0045 [-0.0064, -0.0011] *
- lineament_between_candidate_and_nearest_well: +0.0001 [-0.0001, +0.0005]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
