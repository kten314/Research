# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.197 | 0.656 | 0.147 | 0.541 | 0.31 | 2/338 | 47.6 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19a): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 244 | 0.06 | 0.20 |
| 0.1-0.2 | 77 | 0.14 | 0.29 |
| 0.2-0.3 | 11 | 0.23 | 0.36 |
| 0.3-0.4 | 4 | 0.32 | 0.50 |
| 0.4-0.5 | 1 | 0.40 | 0.00 |
| 0.5-0.6 | 1 | 0.53 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0714 [-0.1685, -0.0331] *
- lineament_between_candidate_and_nearest_well: +0.0376 [-0.0109, +0.0860]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**np19a minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0571 [-0.1166, -0.0331] *
- lineament_between_candidate_and_nearest_well: +0.0222 [-0.0041, +0.0544]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
