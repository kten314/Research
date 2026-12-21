# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.148 | 0.574 | 0.087 | 0.766 | 0.43 | 92/266 | 36.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.204 | 0.599 | 0.182 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.204 | 0.600 | 0.247 | 0.309 | 0.32 | 20/266 | 25.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs38): Brier 0.0613, ECE 0.0687, reservoir fraction 0.035.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 132 | 0.00 | 0.03 |
| 0.1-0.2 | 4 | 0.16 | 0.75 |
| 0.2-0.3 | 8 | 0.25 | 0.25 |
| 0.3-0.4 | 30 | 0.35 | 0.47 |
| 0.4-0.5 | 28 | 0.44 | 0.39 |
| 0.5-0.6 | 46 | 0.53 | 0.37 |
| 0.6-0.7 | 15 | 0.64 | 0.33 |
| 0.7-0.8 | 3 | 0.75 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1102 [-0.1165, -0.0678] *
- lineament_between_candidate_and_nearest_well: -0.0096 [-0.0204, +0.0331]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0599 [-0.0923, +0.0008]
- lineament_between_candidate_and_nearest_well: -0.0073 [-0.0113, +0.0402]

**ccs38 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0503 [-0.1044, +0.0071]
- lineament_between_candidate_and_nearest_well: -0.0023 [-0.0208, +0.0045]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
