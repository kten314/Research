# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.276 | 0.850 | 0.299 | 0.798 | 0.55 | 216/334 | 58.6 | gb35: logit@10 |
| prior | 0.308 | 0.811 | 0.340 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.306 | 0.807 | 0.338 | 0.844 | 0.85 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (gb35): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 77 | 0.05 | 0.03 |
| 0.1-0.2 | 21 | 0.13 | 0.05 |
| 0.2-0.3 | 5 | 0.23 | 0.20 |
| 0.3-0.4 | 15 | 0.35 | 0.20 |
| 0.4-0.5 | 14 | 0.45 | 0.14 |
| 0.5-0.6 | 14 | 0.54 | 0.07 |
| 0.6-0.7 | 25 | 0.64 | 0.16 |
| 0.7-0.8 | 26 | 0.76 | 0.12 |
| 0.8-0.9 | 60 | 0.85 | 0.50 |
| 0.9-1.0 | 77 | 0.95 | 0.52 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1707 [-0.0873, +0.2014]
- lineament_between_candidate_and_nearest_well: -0.0089 [-0.0104, +0.0399]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0225 [-0.0122, +0.0807]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0100, +0.0236]

**gb35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1482 [-0.1090, +0.1801]
- lineament_between_candidate_and_nearest_well: -0.0027 [-0.0114, +0.0163]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
