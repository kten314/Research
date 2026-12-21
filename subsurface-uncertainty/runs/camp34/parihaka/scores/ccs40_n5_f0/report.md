# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.070 | 0.431 | 0.096 | 0.932 | 0.89 | 52/266 | 8.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.204 | 0.599 | 0.182 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.204 | 0.600 | 0.247 | 0.309 | 0.32 | 20/266 | 25.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs40): Brier 0.0577, ECE 0.0615, reservoir fraction 0.035.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 158 | 0.01 | 0.03 |
| 0.1-0.2 | 39 | 0.16 | 0.03 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 13 | 0.35 | 0.38 |
| 0.4-0.5 | 5 | 0.44 | 0.60 |
| 0.5-0.6 | 22 | 0.54 | 0.91 |
| 0.6-0.7 | 14 | 0.67 | 0.93 |
| 0.7-0.8 | 7 | 0.75 | 1.00 |
| 0.8-0.9 | 4 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0678 [-0.0872, +0.0160]
- lineament_between_candidate_and_nearest_well: -0.0024 [-0.0046, +0.0089]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0599 [-0.0923, +0.0008]
- lineament_between_candidate_and_nearest_well: -0.0073 [-0.0113, +0.0402]

**ccs40 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0079 [-0.0138, +0.0379]
- lineament_between_candidate_and_nearest_well: +0.0049 [-0.0353, +0.0090]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
