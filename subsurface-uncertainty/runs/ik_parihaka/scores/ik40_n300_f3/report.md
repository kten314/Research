# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.092 | 0.286 | 0.101 | 0.948 | 0.83 | 129/302 | 20.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik40): Brier 0.0497, ECE 0.0478, reservoir fraction 0.036.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 143 | 0.01 | 0.00 |
| 0.1-0.2 | 9 | 0.14 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 14 | 0.34 | 0.14 |
| 0.4-0.5 | 5 | 0.44 | 0.40 |
| 0.5-0.6 | 40 | 0.52 | 0.20 |
| 0.6-0.7 | 33 | 0.65 | 0.82 |
| 0.7-0.8 | 12 | 0.75 | 0.92 |
| 0.8-0.9 | 23 | 0.84 | 0.78 |
| 0.9-1.0 | 16 | 0.95 | 0.88 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0073 [-0.0319, +0.0485]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0581, +0.0084]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**ik40 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0095 [-0.0840, +0.0326]
- lineament_between_candidate_and_nearest_well: +0.0179 [-0.0012, +0.0469]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
