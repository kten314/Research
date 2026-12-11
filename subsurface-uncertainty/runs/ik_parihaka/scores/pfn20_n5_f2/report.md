# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.107 | 0.369 | 0.155 | 0.958 | 0.78 | 105/273 | 16.2 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn20): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 2 | 0.10 | 0.00 |
| 0.1-0.2 | 109 | 0.14 | 0.00 |
| 0.2-0.3 | 22 | 0.23 | 0.00 |
| 0.3-0.4 | 34 | 0.36 | 0.03 |
| 0.4-0.5 | 33 | 0.44 | 0.33 |
| 0.5-0.6 | 3 | 0.51 | 0.67 |
| 0.6-0.7 | 64 | 0.66 | 0.73 |
| 0.7-0.8 | 6 | 0.70 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0025 [-0.0269, +0.0424]
- lineament_between_candidate_and_nearest_well: -0.0273 [-0.0473, +0.0189]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**pfn20 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0334 [-0.0773, +0.0460]
- lineament_between_candidate_and_nearest_well: -0.0384 [-0.0632, +0.0073]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
