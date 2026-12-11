# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.061 | 0.243 | 0.128 | 0.954 | 0.99 | 87/348 | 7.6 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (pfn21): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 116 | 0.06 | 0.02 |
| 0.1-0.2 | 138 | 0.14 | 0.04 |
| 0.2-0.3 | 6 | 0.21 | 0.00 |
| 0.3-0.4 | 1 | 0.40 | 1.00 |
| 0.4-0.5 | 14 | 0.47 | 0.64 |
| 0.5-0.6 | 20 | 0.56 | 0.90 |
| 0.6-0.7 | 21 | 0.66 | 1.00 |
| 0.7-0.8 | 13 | 0.75 | 1.00 |
| 0.8-0.9 | 19 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0135 [-0.0360, +0.0585]
- lineament_between_candidate_and_nearest_well: +0.0003 [-0.0086, +0.0274]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**pfn21 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0018 [-0.0318, +0.0445]
- lineament_between_candidate_and_nearest_well: +0.0215 [+0.0002, +0.0332] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
