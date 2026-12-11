# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.075 | 0.235 | 0.112 | 0.990 | 0.97 | 40/290 | 18.0 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn25): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 180 | 0.04 | 0.00 |
| 0.1-0.2 | 34 | 0.15 | 0.15 |
| 0.2-0.3 | 16 | 0.26 | 0.44 |
| 0.3-0.4 | 20 | 0.35 | 0.90 |
| 0.4-0.5 | 12 | 0.45 | 1.00 |
| 0.5-0.6 | 4 | 0.59 | 1.00 |
| 0.6-0.7 | 4 | 0.66 | 1.00 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 6 | 0.86 | 1.00 |
| 0.9-1.0 | 9 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0475 [-0.0308, +0.1175]
- lineament_between_candidate_and_nearest_well: -0.0523 [-0.0842, +0.0002]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**pfn25 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0316 [-0.0066, +0.0820]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0061, +0.0261]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
