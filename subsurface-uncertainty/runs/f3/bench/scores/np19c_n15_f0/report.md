# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.218 | 0.731 | 0.189 | 0.636 | 0.28 | 51/338 | 54.2 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19c): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 203 | 0.03 | 0.16 |
| 0.1-0.2 | 50 | 0.14 | 0.40 |
| 0.2-0.3 | 22 | 0.24 | 0.41 |
| 0.3-0.4 | 12 | 0.34 | 0.25 |
| 0.4-0.5 | 15 | 0.44 | 0.27 |
| 0.5-0.6 | 9 | 0.55 | 0.44 |
| 0.6-0.7 | 5 | 0.66 | 0.00 |
| 0.7-0.8 | 11 | 0.76 | 0.36 |
| 0.8-0.9 | 7 | 0.84 | 0.00 |
| 0.9-1.0 | 4 | 0.91 | 0.25 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0458 [-0.1698, +0.0210]
- lineament_between_candidate_and_nearest_well: +0.0064 [-0.0041, +0.0331]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**np19c minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0313 [-0.1169, +0.0200]
- lineament_between_candidate_and_nearest_well: +0.0058 [-0.0038, +0.0265]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
