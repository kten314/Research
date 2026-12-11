# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.164 | 0.487 | 0.141 | 0.906 | 0.89 | 22/330 | 45.0 | gb35: logit@0.1 |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (gb35): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 78 | 0.09 | 0.04 |
| 0.1-0.2 | 166 | 0.14 | 0.14 |
| 0.2-0.3 | 43 | 0.25 | 0.67 |
| 0.3-0.4 | 21 | 0.35 | 0.90 |
| 0.4-0.5 | 15 | 0.44 | 1.00 |
| 0.5-0.6 | 7 | 0.55 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0367 [-0.1149, +0.1615]
- lineament_between_candidate_and_nearest_well: -0.0297 [-0.0954, +0.0470]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**gb35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0106 [+0.0005, +0.0470] *
- lineament_between_candidate_and_nearest_well: +0.0272 [-0.0014, +0.0562]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
