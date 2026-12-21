# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.090 | 0.331 | 0.066 | 0.887 | 0.78 | 72/338 | 21.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.333 | 0.863 | 0.394 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.322 | 0.840 | 0.390 | 0.849 | 0.66 | 338/338 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik38): Brier 0.0206, ECE 0.0187, reservoir fraction 0.037.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 120 | 0.04 | 0.03 |
| 0.1-0.2 | 78 | 0.15 | 0.09 |
| 0.2-0.3 | 31 | 0.25 | 0.29 |
| 0.3-0.4 | 37 | 0.33 | 0.11 |
| 0.4-0.5 | 6 | 0.44 | 0.17 |
| 0.5-0.6 | 14 | 0.52 | 0.36 |
| 0.6-0.7 | 10 | 0.66 | 0.60 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 10 | 0.85 | 1.00 |
| 0.9-1.0 | 29 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0349 [-0.1073, +0.0518]
- lineament_between_candidate_and_nearest_well: +0.0187 [-0.0195, +0.0819]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0370 [+0.0232, +0.0541] *
- lineament_between_candidate_and_nearest_well: -0.0168 [-0.0330, -0.0005] *

**ik38 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0719 [-0.1604, +0.0280]
- lineament_between_candidate_and_nearest_well: +0.0355 [-0.0115, +0.1099]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
