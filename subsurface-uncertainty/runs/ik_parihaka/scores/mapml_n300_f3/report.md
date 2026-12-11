# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.231 | 1.433 | 0.188 | 0.555 | 0.25 | 10/302 | 48.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapml): Brier 0.0390, ECE 0.0387, reservoir fraction 0.036.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 201 | 0.03 | 0.25 |
| 0.1-0.2 | 72 | 0.15 | 0.26 |
| 0.2-0.3 | 9 | 0.25 | 0.22 |
| 0.3-0.4 | 10 | 0.33 | 0.50 |
| 0.4-0.5 | 4 | 0.44 | 0.25 |
| 0.5-0.6 | 3 | 0.52 | 0.67 |
| 0.6-0.7 | 1 | 0.62 | 0.00 |
| 0.8-0.9 | 2 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0375 [-0.0745, +0.0511]
- lineament_between_candidate_and_nearest_well: -0.0910 [-0.1869, +0.0022]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**ik_mapml minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0397 [-0.0791, -0.0094] *
- lineament_between_candidate_and_nearest_well: -0.0493 [-0.0979, +0.0001]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
