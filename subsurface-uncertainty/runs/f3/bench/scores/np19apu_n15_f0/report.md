# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.183 | 0.557 | 0.049 | 0.543 | 0.24 | 14/338 | 51.4 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19apu): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 20 | 0.08 | 0.15 |
| 0.1-0.2 | 109 | 0.15 | 0.21 |
| 0.2-0.3 | 127 | 0.25 | 0.24 |
| 0.3-0.4 | 68 | 0.34 | 0.31 |
| 0.4-0.5 | 12 | 0.44 | 0.08 |
| 0.5-0.6 | 2 | 0.57 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0562 [-0.1756, +0.0205]
- lineament_between_candidate_and_nearest_well: +0.0077 [-0.0065, +0.0337]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**np19apu minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0417 [-0.1228, +0.0116]
- lineament_between_candidate_and_nearest_well: +0.0071 [-0.0037, +0.0232]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
