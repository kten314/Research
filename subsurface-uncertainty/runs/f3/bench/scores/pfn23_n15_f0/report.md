# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.135 | 0.400 | 0.154 | 0.898 | 0.74 | 139/338 | 32.4 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn23): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 113 | 0.02 | 0.03 |
| 0.1-0.2 | 27 | 0.15 | 0.07 |
| 0.2-0.3 | 28 | 0.25 | 0.11 |
| 0.3-0.4 | 31 | 0.36 | 0.00 |
| 0.4-0.5 | 20 | 0.45 | 0.30 |
| 0.5-0.6 | 20 | 0.55 | 0.20 |
| 0.6-0.7 | 21 | 0.67 | 0.29 |
| 0.7-0.8 | 23 | 0.75 | 0.35 |
| 0.8-0.9 | 21 | 0.83 | 0.57 |
| 0.9-1.0 | 34 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0263 [-0.0191, +0.0647]
- lineament_between_candidate_and_nearest_well: +0.0067 [-0.0327, +0.0482]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**pfn23 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0408 [-0.0001, +0.0960]
- lineament_between_candidate_and_nearest_well: +0.0060 [-0.0303, +0.0383]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
