# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.139 | 0.429 | 0.130 | 0.900 | 0.80 | 33/302 | 35.4 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (tta27s): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 195 | 0.03 | 0.07 |
| 0.1-0.2 | 26 | 0.15 | 0.35 |
| 0.2-0.3 | 18 | 0.25 | 0.56 |
| 0.3-0.4 | 30 | 0.34 | 0.77 |
| 0.4-0.5 | 12 | 0.45 | 0.75 |
| 0.5-0.6 | 10 | 0.56 | 0.80 |
| 0.6-0.7 | 6 | 0.64 | 0.83 |
| 0.7-0.8 | 2 | 0.76 | 1.00 |
| 0.8-0.9 | 3 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0118 [-0.0973, +0.0615]
- lineament_between_candidate_and_nearest_well: -0.0102 [-0.0593, +0.0187]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**tta27s minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0032 [-0.0510, +0.0467]
- lineament_between_candidate_and_nearest_well: +0.0423 [-0.0003, +0.0563]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
