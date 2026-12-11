# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.185 | 0.567 | 0.073 | 0.671 | 0.50 | 28/302 | 44.4 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19apu): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 68 | 0.07 | 0.21 |
| 0.1-0.2 | 113 | 0.15 | 0.17 |
| 0.2-0.3 | 60 | 0.24 | 0.30 |
| 0.3-0.4 | 33 | 0.34 | 0.45 |
| 0.4-0.5 | 24 | 0.45 | 0.54 |
| 0.5-0.6 | 2 | 0.54 | 1.00 |
| 0.6-0.7 | 2 | 0.64 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0116 [-0.0497, +0.0692]
- lineament_between_candidate_and_nearest_well: -0.0656 [-0.1086, +0.0029]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**np19apu minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0034 [-0.0091, +0.0152]
- lineament_between_candidate_and_nearest_well: -0.0131 [-0.0402, +0.0034]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
