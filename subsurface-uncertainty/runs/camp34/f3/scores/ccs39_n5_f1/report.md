# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.280 | 0.763 | 0.328 | 0.708 | 0.52 | 290/334 | 83.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.308 | 0.811 | 0.340 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.306 | 0.807 | 0.338 | 0.844 | 0.85 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs39): Brier 0.0843, ECE 0.1027, reservoir fraction 0.058.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 36 | 0.35 | 0.06 |
| 0.4-0.5 | 42 | 0.44 | 0.10 |
| 0.5-0.6 | 77 | 0.53 | 0.22 |
| 0.6-0.7 | 94 | 0.66 | 0.30 |
| 0.7-0.8 | 44 | 0.75 | 0.39 |
| 0.8-0.9 | 30 | 0.82 | 0.53 |
| 0.9-1.0 | 3 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0796 [-0.0686, +0.1064]
- lineament_between_candidate_and_nearest_well: -0.0016 [-0.0030, +0.0323]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0225 [-0.0122, +0.0807]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0100, +0.0236]

**ccs39 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0572 [-0.0904, +0.0824]
- lineament_between_candidate_and_nearest_well: +0.0047 [-0.0028, +0.0087]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
