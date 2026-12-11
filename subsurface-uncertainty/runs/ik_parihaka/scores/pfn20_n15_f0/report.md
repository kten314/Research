# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.049 | 0.168 | 0.109 | 0.977 | 0.91 | 60/266 | 3.8 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (pfn20): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 202 | 0.03 | 0.00 |
| 0.1-0.2 | 1 | 0.10 | 0.00 |
| 0.3-0.4 | 2 | 0.38 | 1.00 |
| 0.4-0.5 | 12 | 0.45 | 1.00 |
| 0.5-0.6 | 11 | 0.56 | 1.00 |
| 0.6-0.7 | 16 | 0.65 | 1.00 |
| 0.7-0.8 | 16 | 0.75 | 0.88 |
| 0.8-0.9 | 6 | 0.83 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0116 [-0.0789, +0.0267]
- lineament_between_candidate_and_nearest_well: -0.0033 [-0.0098, +0.0087]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**pfn20 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0115 [-0.0789, +0.1586]
- lineament_between_candidate_and_nearest_well: +0.0406 [-0.0005, +0.0957]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
