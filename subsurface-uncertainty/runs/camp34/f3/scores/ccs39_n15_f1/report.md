# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.139 | 0.400 | 0.124 | 0.859 | 0.82 | 128/334 | 43.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.267 | 0.727 | 0.273 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.265 | 0.723 | 0.272 | 0.662 | 0.55 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs39): Brier 0.0448, ECE 0.0468, reservoir fraction 0.058.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 115 | 0.01 | 0.01 |
| 0.1-0.2 | 44 | 0.15 | 0.27 |
| 0.2-0.3 | 15 | 0.25 | 0.33 |
| 0.3-0.4 | 32 | 0.35 | 0.28 |
| 0.4-0.5 | 19 | 0.44 | 0.05 |
| 0.5-0.6 | 23 | 0.53 | 0.04 |
| 0.6-0.7 | 23 | 0.66 | 0.22 |
| 0.7-0.8 | 12 | 0.75 | 0.50 |
| 0.8-0.9 | 25 | 0.84 | 0.84 |
| 0.9-1.0 | 26 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0083 [-0.0387, +0.0642]
- lineament_between_candidate_and_nearest_well: -0.0106 [-0.0380, +0.0288]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0052, +0.0101]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0050, +0.0362]

**ccs39 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0474, +0.0694]
- lineament_between_candidate_and_nearest_well: -0.0089 [-0.0335, +0.0262]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
