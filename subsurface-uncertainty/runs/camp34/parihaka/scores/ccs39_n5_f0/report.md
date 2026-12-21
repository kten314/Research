# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.069 | 0.350 | 0.102 | 0.944 | 0.91 | 55/266 | 7.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.204 | 0.599 | 0.182 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.204 | 0.600 | 0.247 | 0.309 | 0.32 | 20/266 | 25.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs39): Brier 0.0574, ECE 0.0614, reservoir fraction 0.035.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 154 | 0.01 | 0.03 |
| 0.1-0.2 | 41 | 0.16 | 0.02 |
| 0.2-0.3 | 5 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.35 | 0.27 |
| 0.4-0.5 | 8 | 0.44 | 0.62 |
| 0.5-0.6 | 21 | 0.54 | 0.90 |
| 0.6-0.7 | 16 | 0.67 | 0.94 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 4 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0657 [-0.0841, +0.0179]
- lineament_between_candidate_and_nearest_well: -0.0028 [-0.0051, +0.0076]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0599 [-0.0923, +0.0008]
- lineament_between_candidate_and_nearest_well: -0.0073 [-0.0113, +0.0402]

**ccs39 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0057 [-0.0126, +0.0386]
- lineament_between_candidate_and_nearest_well: +0.0044 [-0.0348, +0.0077]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
