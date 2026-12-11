# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.060 | 0.237 | 0.142 | 0.980 | 0.91 | 62/266 | 4.6 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (pfn25): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 108 | 0.08 | 0.00 |
| 0.1-0.2 | 66 | 0.13 | 0.00 |
| 0.2-0.3 | 14 | 0.24 | 0.00 |
| 0.3-0.4 | 16 | 0.35 | 0.19 |
| 0.4-0.5 | 6 | 0.47 | 0.67 |
| 0.5-0.6 | 17 | 0.57 | 1.00 |
| 0.6-0.7 | 19 | 0.66 | 0.95 |
| 0.7-0.8 | 13 | 0.74 | 0.77 |
| 0.8-0.9 | 7 | 0.84 | 0.86 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0440, +0.0115]
- lineament_between_candidate_and_nearest_well: -0.0184 [-0.0255, +0.0056]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**pfn25 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0724 [-0.0256, +0.1656]
- lineament_between_candidate_and_nearest_well: +0.0635 [-0.0038, +0.0758]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
