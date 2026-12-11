# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.120 | 0.363 | 0.057 | 0.884 | 0.65 | 73/273 | 25.4 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn25): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 120 | 0.05 | 0.00 |
| 0.1-0.2 | 16 | 0.14 | 0.06 |
| 0.2-0.3 | 29 | 0.26 | 0.31 |
| 0.3-0.4 | 33 | 0.34 | 0.36 |
| 0.4-0.5 | 26 | 0.45 | 0.42 |
| 0.5-0.6 | 24 | 0.55 | 0.62 |
| 0.6-0.7 | 14 | 0.65 | 0.79 |
| 0.7-0.8 | 7 | 0.73 | 0.86 |
| 0.8-0.9 | 4 | 0.83 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0557 [-0.0067, +0.1083]
- lineament_between_candidate_and_nearest_well: -0.0170 [-0.0315, +0.0130]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**pfn25 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0206 [-0.0047, +0.0413]
- lineament_between_candidate_and_nearest_well: +0.0041 [-0.0011, +0.0191]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
