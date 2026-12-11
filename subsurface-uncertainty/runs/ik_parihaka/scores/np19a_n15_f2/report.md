# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.208 | 0.674 | 0.167 | 0.636 | 0.31 | 2/273 | 40.0 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19a): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 203 | 0.05 | 0.21 |
| 0.1-0.2 | 57 | 0.13 | 0.33 |
| 0.2-0.3 | 8 | 0.23 | 0.38 |
| 0.3-0.4 | 3 | 0.35 | 0.33 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |
| 0.7-0.8 | 1 | 0.73 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0786 [-0.0374, +0.1905]
- lineament_between_candidate_and_nearest_well: -0.0524 [-0.0990, +0.0171]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**np19a minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0435 [-0.0233, +0.1063]
- lineament_between_candidate_and_nearest_well: -0.0313 [-0.0644, +0.0230]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
