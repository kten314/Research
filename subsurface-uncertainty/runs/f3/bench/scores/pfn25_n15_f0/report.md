# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.112 | 0.351 | 0.147 | 0.920 | 0.84 | 131/338 | 30.2 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn25): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 112 | 0.02 | 0.04 |
| 0.1-0.2 | 25 | 0.14 | 0.12 |
| 0.2-0.3 | 46 | 0.25 | 0.00 |
| 0.3-0.4 | 23 | 0.34 | 0.09 |
| 0.4-0.5 | 20 | 0.45 | 0.10 |
| 0.5-0.6 | 18 | 0.54 | 0.17 |
| 0.6-0.7 | 26 | 0.65 | 0.27 |
| 0.7-0.8 | 30 | 0.74 | 0.63 |
| 0.8-0.9 | 14 | 0.85 | 1.00 |
| 0.9-1.0 | 24 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0172 [-0.0151, +0.0578]
- lineament_between_candidate_and_nearest_well: +0.0044 [-0.0250, +0.0303]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**pfn25 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0317 [-0.0036, +0.0836]
- lineament_between_candidate_and_nearest_well: +0.0038 [-0.0226, +0.0204]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
