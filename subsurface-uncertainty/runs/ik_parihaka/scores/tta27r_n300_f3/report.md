# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.113 | 0.331 | 0.103 | 0.934 | 0.80 | 55/302 | 27.2 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (tta27r): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 162 | 0.02 | 0.01 |
| 0.1-0.2 | 29 | 0.15 | 0.21 |
| 0.2-0.3 | 36 | 0.24 | 0.44 |
| 0.3-0.4 | 20 | 0.35 | 0.70 |
| 0.4-0.5 | 14 | 0.45 | 0.86 |
| 0.5-0.6 | 12 | 0.55 | 0.42 |
| 0.6-0.7 | 13 | 0.64 | 0.85 |
| 0.7-0.8 | 9 | 0.75 | 1.00 |
| 0.8-0.9 | 7 | 0.85 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0125 [-0.0091, +0.1106]
- lineament_between_candidate_and_nearest_well: -0.0177 [-0.0687, +0.0168]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**tta27r minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0104 [-0.0057, +0.0558]
- lineament_between_candidate_and_nearest_well: +0.0239 [-0.0005, +0.0417]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
