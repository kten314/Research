# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.026 | 0.119 | 0.054 | 0.982 | 0.91 | 63/266 | 2.0 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (pfn25): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 181 | 0.03 | 0.00 |
| 0.1-0.2 | 18 | 0.12 | 0.00 |
| 0.2-0.3 | 4 | 0.23 | 0.00 |
| 0.5-0.6 | 2 | 0.59 | 1.00 |
| 0.6-0.7 | 3 | 0.67 | 1.00 |
| 0.7-0.8 | 12 | 0.76 | 1.00 |
| 0.8-0.9 | 33 | 0.86 | 0.88 |
| 0.9-1.0 | 13 | 0.94 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0104 [-0.0006, +0.0681]
- lineament_between_candidate_and_nearest_well: -0.0171 [-0.0230, +0.0014]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**pfn25 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0080, +0.1045]
- lineament_between_candidate_and_nearest_well: +0.0066 [-0.0103, +0.0116]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
