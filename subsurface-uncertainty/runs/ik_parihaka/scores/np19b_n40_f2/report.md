# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.232 | 0.775 | 0.161 | 0.520 | 0.27 | 74/273 | 49.8 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19b): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 83 | 0.04 | 0.22 |
| 0.1-0.2 | 41 | 0.16 | 0.22 |
| 0.2-0.3 | 41 | 0.25 | 0.27 |
| 0.3-0.4 | 34 | 0.34 | 0.26 |
| 0.4-0.5 | 24 | 0.45 | 0.21 |
| 0.5-0.6 | 17 | 0.55 | 0.41 |
| 0.6-0.7 | 23 | 0.64 | 0.35 |
| 0.7-0.8 | 5 | 0.73 | 0.00 |
| 0.8-0.9 | 2 | 0.86 | 0.00 |
| 0.9-1.0 | 3 | 0.93 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0291 [-0.0435, +0.0750]
- lineament_between_candidate_and_nearest_well: +0.0213 [+0.0105, +0.0328] *

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**np19b minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0129 [-0.0064, +0.0467]
- lineament_between_candidate_and_nearest_well: +0.0279 [+0.0069, +0.0530] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
