# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.065 | 0.252 | 0.132 | 0.964 | 0.97 | 103/348 | 13.0 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (pfn25): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 119 | 0.06 | 0.01 |
| 0.1-0.2 | 65 | 0.14 | 0.08 |
| 0.2-0.3 | 42 | 0.24 | 0.00 |
| 0.3-0.4 | 19 | 0.34 | 0.05 |
| 0.4-0.5 | 19 | 0.45 | 0.16 |
| 0.5-0.6 | 15 | 0.55 | 0.73 |
| 0.6-0.7 | 19 | 0.65 | 0.89 |
| 0.7-0.8 | 14 | 0.74 | 1.00 |
| 0.8-0.9 | 16 | 0.86 | 1.00 |
| 0.9-1.0 | 20 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0313 [-0.0105, +0.0613]
- lineament_between_candidate_and_nearest_well: +0.0049 [-0.0041, +0.0280]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**pfn25 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0160 [-0.0175, +0.0640]
- lineament_between_candidate_and_nearest_well: +0.0261 [-0.0011, +0.0393]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
