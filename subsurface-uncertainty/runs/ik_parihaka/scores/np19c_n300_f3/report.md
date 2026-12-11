# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.168 | 0.499 | 0.085 | 0.797 | 0.55 | 107/302 | 39.0 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19c): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 106 | 0.03 | 0.06 |
| 0.1-0.2 | 36 | 0.15 | 0.19 |
| 0.2-0.3 | 31 | 0.24 | 0.29 |
| 0.3-0.4 | 22 | 0.36 | 0.32 |
| 0.4-0.5 | 20 | 0.44 | 0.30 |
| 0.5-0.6 | 23 | 0.54 | 0.52 |
| 0.6-0.7 | 17 | 0.65 | 0.53 |
| 0.7-0.8 | 19 | 0.75 | 0.32 |
| 0.8-0.9 | 11 | 0.85 | 0.73 |
| 0.9-1.0 | 17 | 0.94 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0176 [-0.0211, +0.0537]
- lineament_between_candidate_and_nearest_well: -0.0264 [-0.0807, +0.0071]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**np19c minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0154 [-0.1030, +0.0634]
- lineament_between_candidate_and_nearest_well: +0.0152 [-0.0337, +0.0646]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
