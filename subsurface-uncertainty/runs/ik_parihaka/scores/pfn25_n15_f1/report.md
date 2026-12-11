# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.094 | 0.311 | 0.160 | 0.979 | 0.91 | 43/290 | 17.2 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn25): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 92 | 0.06 | 0.00 |
| 0.1-0.2 | 93 | 0.14 | 0.03 |
| 0.2-0.3 | 32 | 0.24 | 0.16 |
| 0.3-0.4 | 30 | 0.35 | 0.67 |
| 0.4-0.5 | 17 | 0.45 | 0.94 |
| 0.5-0.6 | 14 | 0.54 | 1.00 |
| 0.6-0.7 | 8 | 0.63 | 1.00 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0129 [-0.0491, +0.0230]
- lineament_between_candidate_and_nearest_well: -0.0590 [-0.1106, +0.0058]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**pfn25 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0667, +0.0705]
- lineament_between_candidate_and_nearest_well: +0.0343 [-0.0297, +0.0881]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
