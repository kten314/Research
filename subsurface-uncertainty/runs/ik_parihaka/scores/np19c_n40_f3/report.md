# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.178 | 0.528 | 0.158 | 0.835 | 0.63 | 152/302 | 39.0 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19c): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 73 | 0.03 | 0.00 |
| 0.1-0.2 | 24 | 0.14 | 0.12 |
| 0.2-0.3 | 30 | 0.25 | 0.10 |
| 0.3-0.4 | 23 | 0.35 | 0.22 |
| 0.4-0.5 | 24 | 0.45 | 0.21 |
| 0.5-0.6 | 27 | 0.55 | 0.41 |
| 0.6-0.7 | 16 | 0.64 | 0.44 |
| 0.7-0.8 | 25 | 0.76 | 0.40 |
| 0.8-0.9 | 32 | 0.85 | 0.53 |
| 0.9-1.0 | 28 | 0.95 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0071 [-0.0454, +0.0473]
- lineament_between_candidate_and_nearest_well: +0.0032 [-0.0253, +0.0230]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**np19c minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0079 [-0.0420, +0.0806]
- lineament_between_candidate_and_nearest_well: +0.0557 [-0.0055, +0.1120]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
