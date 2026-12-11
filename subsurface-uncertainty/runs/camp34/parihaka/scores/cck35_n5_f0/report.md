# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.102 | 0.473 | 0.156 | 0.926 | 0.91 | 105/266 | 25.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.204 | 0.599 | 0.182 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.204 | 0.600 | 0.247 | 0.309 | 0.32 | 20/266 | 25.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (cck35): Brier 0.0593, ECE 0.0656, reservoir fraction 0.035.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 134 | 0.00 | 0.04 |
| 0.1-0.2 | 3 | 0.12 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 21 | 0.36 | 0.05 |
| 0.4-0.5 | 14 | 0.44 | 0.00 |
| 0.5-0.6 | 32 | 0.52 | 0.06 |
| 0.6-0.7 | 11 | 0.65 | 0.45 |
| 0.7-0.8 | 5 | 0.75 | 0.80 |
| 0.8-0.9 | 18 | 0.84 | 1.00 |
| 0.9-1.0 | 25 | 0.97 | 0.88 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0405 [-0.0767, +0.0509]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0412, +0.0249]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0599 [-0.0923, +0.0008]
- lineament_between_candidate_and_nearest_well: -0.0073 [-0.0113, +0.0402]

**cck35 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0194 [-0.0771, +0.1372]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0416, +0.0193]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
