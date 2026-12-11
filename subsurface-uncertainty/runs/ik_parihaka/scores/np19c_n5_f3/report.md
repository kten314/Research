# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.211 | 0.615 | 0.158 | 0.703 | 0.48 | 105/302 | 49.2 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19c): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 108 | 0.04 | 0.10 |
| 0.1-0.2 | 41 | 0.15 | 0.34 |
| 0.2-0.3 | 30 | 0.25 | 0.37 |
| 0.3-0.4 | 18 | 0.34 | 0.22 |
| 0.4-0.5 | 22 | 0.45 | 0.41 |
| 0.5-0.6 | 27 | 0.55 | 0.30 |
| 0.6-0.7 | 10 | 0.66 | 0.50 |
| 0.7-0.8 | 17 | 0.74 | 0.24 |
| 0.8-0.9 | 18 | 0.85 | 0.50 |
| 0.9-1.0 | 11 | 0.94 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0354 [-0.1183, +0.0321]
- lineament_between_candidate_and_nearest_well: +0.0527 [+0.0251, +0.0766] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**np19c minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0028 [-0.1129, +0.0838]
- lineament_between_candidate_and_nearest_well: +0.0369 [-0.0696, +0.0738]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
