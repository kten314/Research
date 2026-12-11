# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.135 | 0.409 | 0.129 | 0.917 | 0.83 | 40/302 | 32.2 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (tta27r): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 202 | 0.03 | 0.06 |
| 0.1-0.2 | 22 | 0.14 | 0.41 |
| 0.2-0.3 | 19 | 0.24 | 0.63 |
| 0.3-0.4 | 19 | 0.35 | 0.84 |
| 0.4-0.5 | 11 | 0.46 | 0.91 |
| 0.5-0.6 | 12 | 0.54 | 0.67 |
| 0.6-0.7 | 12 | 0.64 | 0.83 |
| 0.7-0.8 | 3 | 0.78 | 1.00 |
| 0.8-0.9 | 2 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0133 [-0.0996, +0.0551]
- lineament_between_candidate_and_nearest_well: -0.0188 [-0.0632, +0.0040]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**tta27r minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0017 [-0.0646, +0.0486]
- lineament_between_candidate_and_nearest_well: +0.0338 [-0.0001, +0.0427]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
