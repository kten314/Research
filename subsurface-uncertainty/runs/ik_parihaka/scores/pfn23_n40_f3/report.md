# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.136 | 0.412 | 0.131 | 0.916 | 0.83 | 40/302 | 32.2 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn23): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 200 | 0.03 | 0.06 |
| 0.1-0.2 | 24 | 0.14 | 0.42 |
| 0.2-0.3 | 19 | 0.24 | 0.63 |
| 0.3-0.4 | 19 | 0.34 | 0.84 |
| 0.4-0.5 | 12 | 0.45 | 0.92 |
| 0.5-0.6 | 15 | 0.54 | 0.67 |
| 0.6-0.7 | 8 | 0.63 | 0.88 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 2 | 0.82 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0138 [-0.0987, +0.0543]
- lineament_between_candidate_and_nearest_well: -0.0203 [-0.0654, +0.0027]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**pfn23 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0012 [-0.0626, +0.0466]
- lineament_between_candidate_and_nearest_well: +0.0322 [-0.0002, +0.0407]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
