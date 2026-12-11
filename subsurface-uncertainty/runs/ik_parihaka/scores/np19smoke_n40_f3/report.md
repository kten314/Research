# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19smoke | 0.259 | 1.024 | 0.249 | 0.683 | 0.33 | 0/302 | 49.2 | np19smoke: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19smoke): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19smoke):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 302 | 0.02 | 0.27 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19smoke** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0467 [-0.1211, +0.0626]
- lineament_between_candidate_and_nearest_well: -0.1063 [-0.1851, +0.0000]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**np19smoke minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0317 [-0.0810, +0.0233]
- lineament_between_candidate_and_nearest_well: -0.0538 [-0.0825, +0.0002]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
