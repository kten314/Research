# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.146 | 0.427 | 0.117 | 0.846 | 0.72 | 129/334 | 43.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.267 | 0.727 | 0.273 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.265 | 0.723 | 0.272 | 0.662 | 0.55 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik39): Brier 0.0456, ECE 0.0455, reservoir fraction 0.058.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 114 | 0.01 | 0.04 |
| 0.1-0.2 | 49 | 0.15 | 0.18 |
| 0.2-0.3 | 14 | 0.25 | 0.43 |
| 0.3-0.4 | 28 | 0.35 | 0.29 |
| 0.4-0.5 | 20 | 0.44 | 0.00 |
| 0.5-0.6 | 19 | 0.52 | 0.21 |
| 0.6-0.7 | 32 | 0.66 | 0.38 |
| 0.7-0.8 | 14 | 0.75 | 0.43 |
| 0.8-0.9 | 28 | 0.83 | 0.79 |
| 0.9-1.0 | 16 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0152 [-0.0255, +0.0657]
- lineament_between_candidate_and_nearest_well: -0.0113 [-0.0395, +0.0302]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0052, +0.0101]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0050, +0.0362]

**ik39 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0144 [-0.0342, +0.0709]
- lineament_between_candidate_and_nearest_well: -0.0096 [-0.0350, +0.0252]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
