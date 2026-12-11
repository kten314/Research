# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.196 | 0.618 | 0.163 | 0.734 | 0.42 | 4/273 | 38.8 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19a): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 195 | 0.05 | 0.16 |
| 0.1-0.2 | 55 | 0.13 | 0.45 |
| 0.2-0.3 | 16 | 0.24 | 0.38 |
| 0.3-0.4 | 3 | 0.34 | 0.67 |
| 0.4-0.5 | 3 | 0.43 | 1.00 |
| 0.6-0.7 | 1 | 0.66 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0163 [-0.0596, +0.0539]
- lineament_between_candidate_and_nearest_well: -0.0061 [-0.0482, +0.0286]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**np19a minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0002 [-0.0224, +0.0133]
- lineament_between_candidate_and_nearest_well: +0.0004 [-0.0093, +0.0099]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
