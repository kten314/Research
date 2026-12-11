# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.054 | 0.170 | 0.093 | 0.995 | 0.98 | 56/290 | 9.4 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn25): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 203 | 0.02 | 0.00 |
| 0.1-0.2 | 15 | 0.14 | 0.27 |
| 0.2-0.3 | 12 | 0.27 | 0.67 |
| 0.3-0.4 | 4 | 0.34 | 0.75 |
| 0.4-0.5 | 9 | 0.45 | 1.00 |
| 0.5-0.6 | 7 | 0.56 | 0.86 |
| 0.6-0.7 | 8 | 0.65 | 1.00 |
| 0.7-0.8 | 11 | 0.75 | 1.00 |
| 0.8-0.9 | 11 | 0.84 | 1.00 |
| 0.9-1.0 | 10 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0171 [-0.0100, +0.0482]
- lineament_between_candidate_and_nearest_well: -0.0442 [-0.1007, +0.0001]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**pfn25 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0037 [-0.0194, +0.0110]
- lineament_between_candidate_and_nearest_well: -0.0004 [-0.0524, +0.0154]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
