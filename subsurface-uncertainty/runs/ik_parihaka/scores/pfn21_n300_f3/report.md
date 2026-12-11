# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.138 | 0.391 | 0.152 | 0.950 | 0.82 | 29/302 | 34.8 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn21): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 194 | 0.01 | 0.03 |
| 0.1-0.2 | 39 | 0.14 | 0.54 |
| 0.2-0.3 | 23 | 0.25 | 0.74 |
| 0.3-0.4 | 17 | 0.35 | 0.71 |
| 0.4-0.5 | 5 | 0.47 | 0.40 |
| 0.5-0.6 | 13 | 0.55 | 1.00 |
| 0.6-0.7 | 7 | 0.64 | 1.00 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0181 [-0.0038, +0.1434]
- lineament_between_candidate_and_nearest_well: -0.0282 [-0.0786, +0.0138]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**pfn21 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0057, +0.0725]
- lineament_between_candidate_and_nearest_well: +0.0134 [-0.0003, +0.0252]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
