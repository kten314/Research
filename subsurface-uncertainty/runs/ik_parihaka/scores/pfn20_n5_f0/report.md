# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.073 | 0.284 | 0.214 | 0.991 | 0.91 | 63/266 | 2.0 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (pfn20): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 27 | 0.09 | 0.00 |
| 0.1-0.2 | 110 | 0.13 | 0.00 |
| 0.2-0.3 | 58 | 0.25 | 0.00 |
| 0.3-0.4 | 8 | 0.31 | 0.00 |
| 0.4-0.5 | 9 | 0.48 | 1.00 |
| 0.5-0.6 | 38 | 0.55 | 0.87 |
| 0.6-0.7 | 16 | 0.63 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0052 [-0.0391, +0.0238]
- lineament_between_candidate_and_nearest_well: -0.0270 [-0.0326, +0.0041]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**pfn20 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0884 [+0.0047, +0.1705] *
- lineament_between_candidate_and_nearest_well: +0.0548 [-0.0053, +0.0674]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
