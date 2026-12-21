# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.258 | 0.708 | 0.325 | 0.724 | 0.60 | 316/334 | 92.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.308 | 0.811 | 0.340 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.306 | 0.807 | 0.338 | 0.844 | 0.85 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs38): Brier 0.0814, ECE 0.1115, reservoir fraction 0.058.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.3-0.4 | 18 | 0.36 | 0.06 |
| 0.4-0.5 | 39 | 0.44 | 0.15 |
| 0.5-0.6 | 166 | 0.54 | 0.16 |
| 0.6-0.7 | 88 | 0.65 | 0.36 |
| 0.7-0.8 | 13 | 0.75 | 0.92 |
| 0.8-0.9 | 10 | 0.83 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0270 [-0.0349, +0.0895]
- lineament_between_candidate_and_nearest_well: -0.0025 [-0.0073, +0.0234]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0225 [-0.0122, +0.0807]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0100, +0.0236]

**ccs38 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0045 [-0.0566, +0.0247]
- lineament_between_candidate_and_nearest_well: +0.0038 [-0.0054, +0.0055]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
