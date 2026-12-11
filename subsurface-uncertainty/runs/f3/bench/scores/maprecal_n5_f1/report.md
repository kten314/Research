# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.250 | 0.693 | 0.278 | 0.690 | 0.49 | 289/334 | 85.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_maprecal): Brier 0.0612, ECE 0.0579, reservoir fraction 0.058.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 1 | 0.19 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 40 | 0.36 | 0.12 |
| 0.4-0.5 | 60 | 0.44 | 0.15 |
| 0.5-0.6 | 129 | 0.53 | 0.25 |
| 0.6-0.7 | 69 | 0.65 | 0.30 |
| 0.7-0.8 | 22 | 0.75 | 0.55 |
| 0.8-0.9 | 9 | 0.83 | 0.89 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0030 [-0.0117, +0.0295]
- lineament_between_candidate_and_nearest_well: +0.0046 [+0.0002, +0.0331] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**ik_maprecal minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0050 [-0.0276, +0.0728]
- lineament_between_candidate_and_nearest_well: +0.0067 [-0.0043, +0.0116]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
