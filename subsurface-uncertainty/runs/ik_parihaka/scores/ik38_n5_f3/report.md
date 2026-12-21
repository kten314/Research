# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.247 | 1.849 | 0.213 | 0.491 | 0.17 | 0/302 | 49.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik38): Brier 0.0486, ECE 0.0591, reservoir fraction 0.036.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 234 | 0.03 | 0.28 |
| 0.1-0.2 | 65 | 0.14 | 0.23 |
| 0.2-0.3 | 3 | 0.25 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0312 [-0.1782, +0.1066]
- lineament_between_candidate_and_nearest_well: +0.0096 [-0.0357, +0.1349]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**ik38 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0070 [-0.0094, +0.0239]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0148, +0.0014]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
