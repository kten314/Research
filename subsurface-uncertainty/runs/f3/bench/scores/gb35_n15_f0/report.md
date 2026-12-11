# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.226 | 0.840 | 0.238 | 0.749 | 0.56 | 145/338 | 49.8 | gb35: logit@10 |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (gb35): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 138 | 0.02 | 0.12 |
| 0.1-0.2 | 29 | 0.14 | 0.07 |
| 0.2-0.3 | 18 | 0.26 | 0.11 |
| 0.3-0.4 | 8 | 0.35 | 0.25 |
| 0.4-0.5 | 10 | 0.44 | 0.00 |
| 0.5-0.6 | 17 | 0.56 | 0.24 |
| 0.6-0.7 | 24 | 0.65 | 0.21 |
| 0.7-0.8 | 12 | 0.76 | 0.25 |
| 0.8-0.9 | 22 | 0.86 | 0.41 |
| 0.9-1.0 | 60 | 0.96 | 0.57 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0112 [-0.0581, +0.1006]
- lineament_between_candidate_and_nearest_well: +0.0035 [-0.0465, +0.0485]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**gb35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0257 [-0.0635, +0.1287]
- lineament_between_candidate_and_nearest_well: +0.0028 [-0.0441, +0.0419]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
