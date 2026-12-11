# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.131 | 0.384 | 0.143 | 0.928 | 0.82 | 49/302 | 27.8 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (unetcwf): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 150 | 0.04 | 0.01 |
| 0.1-0.2 | 57 | 0.14 | 0.23 |
| 0.2-0.3 | 26 | 0.24 | 0.46 |
| 0.3-0.4 | 20 | 0.33 | 0.75 |
| 0.4-0.5 | 18 | 0.43 | 0.94 |
| 0.5-0.6 | 25 | 0.53 | 0.84 |
| 0.6-0.7 | 5 | 0.64 | 0.40 |
| 0.7-0.8 | 1 | 0.74 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0007 [-0.0123, +0.0800]
- lineament_between_candidate_and_nearest_well: -0.0325 [-0.0766, +0.0069]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**unetcwf minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0015 [-0.0057, +0.0103]
- lineament_between_candidate_and_nearest_well: +0.0092 [-0.0011, +0.0163]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
