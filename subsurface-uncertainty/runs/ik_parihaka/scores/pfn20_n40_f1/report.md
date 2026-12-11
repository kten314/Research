# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.056 | 0.191 | 0.087 | 0.985 | 0.91 | 77/290 | 7.8 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn20): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 175 | 0.03 | 0.00 |
| 0.1-0.2 | 17 | 0.14 | 0.00 |
| 0.2-0.3 | 9 | 0.25 | 0.11 |
| 0.3-0.4 | 10 | 0.35 | 0.30 |
| 0.4-0.5 | 24 | 0.45 | 0.67 |
| 0.5-0.6 | 19 | 0.55 | 0.74 |
| 0.6-0.7 | 10 | 0.66 | 1.00 |
| 0.7-0.8 | 10 | 0.75 | 1.00 |
| 0.8-0.9 | 10 | 0.86 | 1.00 |
| 0.9-1.0 | 6 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0301 [-0.0211, +0.0642]
- lineament_between_candidate_and_nearest_well: -0.0349 [-0.0486, -0.0000] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**pfn20 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0142 [-0.0066, +0.0482]
- lineament_between_candidate_and_nearest_well: +0.0312 [-0.0294, +0.0669]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
