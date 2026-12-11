# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.097 | 0.354 | 0.230 | 0.965 | 0.97 | 111/348 | 16.2 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (pfn21): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 110 | 0.15 | 0.00 |
| 0.2-0.3 | 55 | 0.25 | 0.09 |
| 0.3-0.4 | 72 | 0.34 | 0.03 |
| 0.4-0.5 | 22 | 0.44 | 0.00 |
| 0.5-0.6 | 1 | 0.50 | 0.00 |
| 0.6-0.7 | 69 | 0.64 | 0.90 |
| 0.7-0.8 | 19 | 0.74 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0217 [+0.0033, +0.0539] *
- lineament_between_candidate_and_nearest_well: -0.0025 [-0.0036, +0.0078]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**pfn21 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1416 [+0.0110, +0.1780] *
- lineament_between_candidate_and_nearest_well: -0.0037 [-0.0164, +0.0052]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
