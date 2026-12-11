# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.096 | 0.303 | 0.107 | 0.948 | 0.78 | 108/273 | 17.4 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn20): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 133 | 0.03 | 0.00 |
| 0.2-0.3 | 14 | 0.26 | 0.00 |
| 0.3-0.4 | 17 | 0.35 | 0.06 |
| 0.4-0.5 | 31 | 0.45 | 0.26 |
| 0.5-0.6 | 35 | 0.56 | 0.69 |
| 0.6-0.7 | 32 | 0.64 | 0.75 |
| 0.7-0.8 | 11 | 0.73 | 0.91 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0497 [-0.0010, +0.0879]
- lineament_between_candidate_and_nearest_well: -0.0195 [-0.0303, +0.0135]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**pfn20 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0145 [-0.0066, +0.0646]
- lineament_between_candidate_and_nearest_well: +0.0016 [-0.0033, +0.0226]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
