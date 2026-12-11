# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.219 | 2.218 | 0.267 | 0.870 | 0.89 | 210/330 | 46.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.237 | 0.668 | 0.173 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.173 | 0.818 | 0.56 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (rk35): Brier 0.0977, ECE 0.0965, reservoir fraction 0.101.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 101 | 0.00 | 0.01 |
| 0.1-0.2 | 2 | 0.12 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 16 | 0.36 | 0.00 |
| 0.4-0.5 | 29 | 0.44 | 0.00 |
| 0.5-0.6 | 19 | 0.54 | 0.00 |
| 0.6-0.7 | 7 | 0.66 | 0.00 |
| 0.7-0.8 | 15 | 0.75 | 0.47 |
| 0.8-0.9 | 9 | 0.84 | 0.67 |
| 0.9-1.0 | 131 | 1.00 | 0.63 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0522 [-0.1133, +0.1449]
- lineament_between_candidate_and_nearest_well: +0.0309 [-0.0104, +0.0497]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0300, +0.0181]
- lineament_between_candidate_and_nearest_well: +0.0041 [+0.0013, +0.0350] *

**rk35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0507 [-0.1306, +0.1666]
- lineament_between_candidate_and_nearest_well: +0.0269 [-0.0153, +0.0468]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
