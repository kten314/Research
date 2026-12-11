# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.116 | 0.364 | 0.077 | 0.908 | 0.77 | 58/302 | 27.4 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (tta27s): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 171 | 0.02 | 0.05 |
| 0.1-0.2 | 27 | 0.15 | 0.22 |
| 0.2-0.3 | 25 | 0.25 | 0.32 |
| 0.3-0.4 | 21 | 0.35 | 0.67 |
| 0.4-0.5 | 12 | 0.45 | 0.67 |
| 0.5-0.6 | 11 | 0.54 | 0.64 |
| 0.6-0.7 | 14 | 0.65 | 0.64 |
| 0.7-0.8 | 11 | 0.75 | 1.00 |
| 0.8-0.9 | 9 | 0.85 | 1.00 |
| 0.9-1.0 | 1 | 0.90 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0152 [-0.0064, +0.1235]
- lineament_between_candidate_and_nearest_well: -0.0110 [-0.0638, +0.0297]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**tta27s minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0131 [-0.0058, +0.0604]
- lineament_between_candidate_and_nearest_well: +0.0306 [-0.0007, +0.0524]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
