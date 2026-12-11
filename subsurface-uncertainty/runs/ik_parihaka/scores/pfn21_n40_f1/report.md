# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.086 | 0.250 | 0.128 | 0.981 | 0.90 | 35/290 | 22.0 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn21): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 190 | 0.02 | 0.00 |
| 0.1-0.2 | 15 | 0.15 | 0.07 |
| 0.2-0.3 | 31 | 0.25 | 0.68 |
| 0.3-0.4 | 19 | 0.35 | 0.74 |
| 0.4-0.5 | 7 | 0.45 | 0.86 |
| 0.5-0.6 | 8 | 0.56 | 1.00 |
| 0.6-0.7 | 8 | 0.66 | 1.00 |
| 0.7-0.8 | 5 | 0.76 | 1.00 |
| 0.8-0.9 | 6 | 0.85 | 1.00 |
| 0.9-1.0 | 1 | 0.92 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0521 [-0.0280, +0.1206]
- lineament_between_candidate_and_nearest_well: -0.0509 [-0.0757, +0.0001]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**pfn21 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0362 [-0.0068, +0.0911]
- lineament_between_candidate_and_nearest_well: +0.0152 [-0.0086, +0.0331]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
