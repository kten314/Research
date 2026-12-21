# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.079 | 0.245 | 0.086 | 0.967 | 0.84 | 100/273 | 13.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.299 | 0.793 | 0.338 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.271 | 0.735 | 0.355 | 0.847 | 0.73 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik39): Brier 0.0395, ECE 0.0379, reservoir fraction 0.035.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 142 | 0.00 | 0.00 |
| 0.1-0.2 | 14 | 0.16 | 0.00 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 9 | 0.34 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 13 | 0.53 | 0.23 |
| 0.6-0.7 | 9 | 0.67 | 0.44 |
| 0.7-0.8 | 6 | 0.75 | 0.50 |
| 0.8-0.9 | 33 | 0.85 | 0.73 |
| 0.9-1.0 | 38 | 0.96 | 0.87 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0542 [-0.0017, +0.0853]
- lineament_between_candidate_and_nearest_well: +0.0015 [-0.0172, +0.0205]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0284 [+0.0242, +0.0390] *
- lineament_between_candidate_and_nearest_well: +0.0020 [-0.0013, +0.0061]

**ik39 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0258 [-0.0406, +0.0614]
- lineament_between_candidate_and_nearest_well: -0.0005 [-0.0208, +0.0174]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
