# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.162 | 0.511 | 0.060 | 0.673 | 0.41 | 28/338 | 41.0 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19a): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 106 | 0.07 | 0.12 |
| 0.1-0.2 | 106 | 0.14 | 0.21 |
| 0.2-0.3 | 72 | 0.25 | 0.26 |
| 0.3-0.4 | 26 | 0.34 | 0.27 |
| 0.4-0.5 | 13 | 0.46 | 0.38 |
| 0.5-0.6 | 13 | 0.56 | 0.77 |
| 0.6-0.7 | 1 | 0.63 | 1.00 |
| 0.7-0.8 | 1 | 0.74 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0225 [-0.0803, +0.0068]
- lineament_between_candidate_and_nearest_well: +0.0060 [-0.0076, +0.0291]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**np19a minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0080 [-0.0282, +0.0049]
- lineament_between_candidate_and_nearest_well: +0.0053 [-0.0052, +0.0191]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
