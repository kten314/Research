# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.202 | 0.607 | 0.143 | 0.730 | 0.52 | 140/302 | 43.2 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19b): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 49 | 0.04 | 0.08 |
| 0.1-0.2 | 42 | 0.15 | 0.14 |
| 0.2-0.3 | 30 | 0.24 | 0.10 |
| 0.3-0.4 | 41 | 0.35 | 0.17 |
| 0.4-0.5 | 24 | 0.44 | 0.33 |
| 0.5-0.6 | 29 | 0.54 | 0.48 |
| 0.6-0.7 | 35 | 0.64 | 0.34 |
| 0.7-0.8 | 26 | 0.74 | 0.58 |
| 0.8-0.9 | 17 | 0.86 | 0.41 |
| 0.9-1.0 | 9 | 0.94 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0364 [-0.0100, +0.0659]
- lineament_between_candidate_and_nearest_well: +0.0006 [-0.0324, +0.0326]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**np19b minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0343 [-0.0752, +0.0779]
- lineament_between_candidate_and_nearest_well: +0.0422 [-0.0054, +0.0811]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
