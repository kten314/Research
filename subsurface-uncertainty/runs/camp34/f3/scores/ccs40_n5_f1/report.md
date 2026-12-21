# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.194 | 0.574 | 0.126 | 0.590 | 0.42 | 90/334 | 58.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.308 | 0.811 | 0.340 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.306 | 0.807 | 0.338 | 0.844 | 0.85 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs40): Brier 0.0546, ECE 0.0569, reservoir fraction 0.058.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 46 | 0.17 | 0.09 |
| 0.2-0.3 | 60 | 0.25 | 0.32 |
| 0.3-0.4 | 138 | 0.34 | 0.25 |
| 0.4-0.5 | 35 | 0.44 | 0.29 |
| 0.5-0.6 | 46 | 0.52 | 0.24 |
| 0.6-0.7 | 7 | 0.65 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0173 [-0.0977, +0.0362]
- lineament_between_candidate_and_nearest_well: +0.0137 [+0.0050, +0.0189] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0225 [-0.0122, +0.0807]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0100, +0.0236]

**ccs40 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0398 [-0.1792, +0.0378]
- lineament_between_candidate_and_nearest_well: +0.0200 [-0.0070, +0.0268]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
