# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.106 | 0.371 | 0.239 | 0.962 | 0.96 | 141/348 | 28.2 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (pfn20): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 5 | 0.10 | 0.00 |
| 0.1-0.2 | 115 | 0.14 | 0.00 |
| 0.2-0.3 | 35 | 0.25 | 0.11 |
| 0.3-0.4 | 49 | 0.36 | 0.06 |
| 0.4-0.5 | 43 | 0.44 | 0.00 |
| 0.5-0.6 | 13 | 0.53 | 0.00 |
| 0.6-0.7 | 61 | 0.65 | 0.89 |
| 0.7-0.8 | 25 | 0.74 | 1.00 |
| 0.8-0.9 | 2 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0361 [+0.0149, +0.0680] *
- lineament_between_candidate_and_nearest_well: -0.0041 [-0.0051, +0.0084]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**pfn20 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1561 [+0.0167, +0.1944] *
- lineament_between_candidate_and_nearest_well: -0.0054 [-0.0175, +0.0068]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
