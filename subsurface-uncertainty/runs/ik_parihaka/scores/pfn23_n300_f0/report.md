# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.030 | 0.114 | 0.049 | 0.992 | 0.92 | 71/266 | 5.2 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (pfn23): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 175 | 0.01 | 0.00 |
| 0.1-0.2 | 9 | 0.14 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.35 | 0.00 |
| 0.4-0.5 | 5 | 0.45 | 0.00 |
| 0.6-0.7 | 3 | 0.62 | 0.00 |
| 0.7-0.8 | 5 | 0.77 | 0.80 |
| 0.8-0.9 | 36 | 0.87 | 0.92 |
| 0.9-1.0 | 22 | 0.92 | 0.95 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0107, +0.0185]
- lineament_between_candidate_and_nearest_well: -0.0046 [-0.0143, +0.0067]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**pfn23 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0226 [-0.0803, +0.0099]
- lineament_between_candidate_and_nearest_well: +0.0348 [-0.0114, +0.0621]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
