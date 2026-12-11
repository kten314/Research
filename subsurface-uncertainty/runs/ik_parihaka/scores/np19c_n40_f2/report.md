# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.227 | 0.706 | 0.180 | 0.639 | 0.31 | 74/273 | 45.8 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19c): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 132 | 0.03 | 0.17 |
| 0.1-0.2 | 31 | 0.14 | 0.26 |
| 0.2-0.3 | 20 | 0.24 | 0.20 |
| 0.3-0.4 | 16 | 0.35 | 0.50 |
| 0.4-0.5 | 18 | 0.46 | 0.39 |
| 0.5-0.6 | 19 | 0.55 | 0.32 |
| 0.6-0.7 | 10 | 0.66 | 0.40 |
| 0.7-0.8 | 14 | 0.76 | 0.36 |
| 0.8-0.9 | 9 | 0.86 | 0.11 |
| 0.9-1.0 | 4 | 0.92 | 0.25 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0137 [-0.0345, +0.0510]
- lineament_between_candidate_and_nearest_well: -0.0155 [-0.0515, +0.0032]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**np19c minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0024 [-0.0076, +0.0157]
- lineament_between_candidate_and_nearest_well: -0.0090 [-0.0381, +0.0033]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
