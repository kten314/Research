# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.232 | 0.758 | 0.202 | 0.631 | 0.40 | 0/302 | 49.2 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19a): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 249 | 0.05 | 0.24 |
| 0.1-0.2 | 45 | 0.13 | 0.42 |
| 0.2-0.3 | 7 | 0.25 | 0.57 |
| 0.3-0.4 | 1 | 0.34 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0376 [-0.1812, +0.0898]
- lineament_between_candidate_and_nearest_well: +0.0112 [-0.0334, +0.1248]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**np19a minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0006 [-0.0263, +0.0209]
- lineament_between_candidate_and_nearest_well: -0.0045 [-0.0242, +0.0023]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
