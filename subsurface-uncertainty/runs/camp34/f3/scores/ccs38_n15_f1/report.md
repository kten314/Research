# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.168 | 0.505 | 0.199 | 0.836 | 0.75 | 168/334 | 49.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.267 | 0.727 | 0.273 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.265 | 0.723 | 0.272 | 0.662 | 0.55 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs38): Brier 0.0524, ECE 0.0716, reservoir fraction 0.058.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 8 | 0.05 | 0.00 |
| 0.1-0.2 | 50 | 0.17 | 0.02 |
| 0.2-0.3 | 38 | 0.25 | 0.08 |
| 0.3-0.4 | 70 | 0.35 | 0.19 |
| 0.4-0.5 | 30 | 0.44 | 0.13 |
| 0.5-0.6 | 41 | 0.53 | 0.15 |
| 0.6-0.7 | 42 | 0.65 | 0.33 |
| 0.7-0.8 | 16 | 0.75 | 0.69 |
| 0.8-0.9 | 20 | 0.84 | 0.80 |
| 0.9-1.0 | 19 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0221 [-0.0172, +0.0623]
- lineament_between_candidate_and_nearest_well: -0.0152 [-0.0471, +0.0312]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0052, +0.0101]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0050, +0.0362]

**ccs38 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0214 [-0.0251, +0.0675]
- lineament_between_candidate_and_nearest_well: -0.0136 [-0.0421, +0.0244]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
