# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.126 | 0.369 | 0.128 | 0.934 | 0.80 | 46/302 | 30.6 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn23): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 186 | 0.01 | 0.03 |
| 0.1-0.2 | 39 | 0.14 | 0.44 |
| 0.2-0.3 | 20 | 0.25 | 0.70 |
| 0.3-0.4 | 11 | 0.35 | 0.73 |
| 0.4-0.5 | 9 | 0.45 | 0.89 |
| 0.5-0.6 | 12 | 0.56 | 0.42 |
| 0.6-0.7 | 9 | 0.65 | 0.89 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 7 | 0.84 | 1.00 |
| 0.9-1.0 | 4 | 0.91 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0193 [-0.0053, +0.1418]
- lineament_between_candidate_and_nearest_well: -0.0162 [-0.0802, +0.0245]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**pfn23 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0171 [-0.0057, +0.0759]
- lineament_between_candidate_and_nearest_well: +0.0255 [-0.0003, +0.0458]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
