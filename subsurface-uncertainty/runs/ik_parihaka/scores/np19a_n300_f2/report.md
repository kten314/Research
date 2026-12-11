# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.206 | 0.663 | 0.181 | 0.739 | 0.45 | 1/273 | 40.6 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19a): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 217 | 0.05 | 0.19 |
| 0.1-0.2 | 46 | 0.13 | 0.46 |
| 0.2-0.3 | 8 | 0.23 | 0.38 |
| 0.3-0.4 | 1 | 0.35 | 1.00 |
| 0.6-0.7 | 1 | 0.67 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0046 [-0.0697, +0.0273]
- lineament_between_candidate_and_nearest_well: -0.0603 [-0.0831, +0.0004]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**np19a minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0163 [-0.0580, -0.0065] *
- lineament_between_candidate_and_nearest_well: -0.0236 [-0.0279, +0.0003]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
