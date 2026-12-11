# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.226 | 2.672 | 0.225 | 0.719 | 0.58 | 82/302 | 38.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.236 | 0.665 | 0.195 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.204 | 0.811 | 0.68 | 302/302 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (rk35): Brier 0.0733, ECE 0.0755, reservoir fraction 0.036.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 212 | 0.00 | 0.15 |
| 0.1-0.2 | 3 | 0.12 | 1.00 |
| 0.2-0.3 | 3 | 0.25 | 0.67 |
| 0.3-0.4 | 2 | 0.31 | 0.50 |
| 0.4-0.5 | 3 | 0.44 | 0.67 |
| 0.5-0.6 | 2 | 0.56 | 0.50 |
| 0.6-0.7 | 8 | 0.67 | 0.12 |
| 0.7-0.8 | 3 | 0.75 | 0.33 |
| 0.8-0.9 | 10 | 0.82 | 0.80 |
| 0.9-1.0 | 56 | 1.00 | 0.55 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0599 [-0.0481, +0.1453]
- lineament_between_candidate_and_nearest_well: -0.0280 [-0.1059, +0.0044]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [+0.0057, +0.0258] *
- lineament_between_candidate_and_nearest_well: -0.0083 [-0.0123, -0.0001] *

**rk35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0437 [-0.0550, +0.1195]
- lineament_between_candidate_and_nearest_well: -0.0197 [-0.1006, +0.0095]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
