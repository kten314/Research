# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.148 | 0.430 | 0.126 | 0.847 | 0.75 | 132/334 | 44.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.267 | 0.727 | 0.273 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.265 | 0.723 | 0.272 | 0.662 | 0.55 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik40): Brier 0.0435, ECE 0.0434, reservoir fraction 0.058.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 119 | 0.01 | 0.03 |
| 0.1-0.2 | 45 | 0.15 | 0.20 |
| 0.2-0.3 | 17 | 0.25 | 0.41 |
| 0.3-0.4 | 21 | 0.34 | 0.29 |
| 0.4-0.5 | 23 | 0.44 | 0.04 |
| 0.5-0.6 | 18 | 0.52 | 0.22 |
| 0.6-0.7 | 23 | 0.66 | 0.26 |
| 0.7-0.8 | 19 | 0.75 | 0.63 |
| 0.8-0.9 | 29 | 0.84 | 0.62 |
| 0.9-1.0 | 20 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0197 [-0.0204, +0.0699]
- lineament_between_candidate_and_nearest_well: -0.0158 [-0.0482, +0.0305]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0052, +0.0101]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0050, +0.0362]

**ik40 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0190 [-0.0291, +0.0752]
- lineament_between_candidate_and_nearest_well: -0.0141 [-0.0437, +0.0246]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
