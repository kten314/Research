# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.176 | 0.529 | 0.077 | 0.699 | 0.45 | 16/273 | 40.6 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19apu): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 62 | 0.07 | 0.10 |
| 0.1-0.2 | 117 | 0.14 | 0.21 |
| 0.2-0.3 | 52 | 0.25 | 0.35 |
| 0.3-0.4 | 26 | 0.35 | 0.50 |
| 0.4-0.5 | 8 | 0.43 | 0.50 |
| 0.5-0.6 | 7 | 0.54 | 0.29 |
| 0.6-0.7 | 1 | 0.64 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0057 [-0.0427, +0.0267]
- lineament_between_candidate_and_nearest_well: -0.0406 [-0.0640, +0.0066]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**np19apu minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0152 [-0.0310, -0.0077] *
- lineament_between_candidate_and_nearest_well: -0.0040 [-0.0078, +0.0065]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
