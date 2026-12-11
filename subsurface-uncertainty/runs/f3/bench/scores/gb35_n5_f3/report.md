# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.138 | 0.414 | 0.127 | 0.917 | 0.82 | 53/330 | 33.4 | gb35: logit@10 |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (gb35): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 201 | 0.02 | 0.06 |
| 0.1-0.2 | 32 | 0.15 | 0.44 |
| 0.2-0.3 | 19 | 0.25 | 0.47 |
| 0.3-0.4 | 25 | 0.36 | 0.60 |
| 0.4-0.5 | 14 | 0.45 | 0.86 |
| 0.5-0.6 | 18 | 0.54 | 0.78 |
| 0.6-0.7 | 9 | 0.64 | 0.89 |
| 0.7-0.8 | 5 | 0.76 | 1.00 |
| 0.8-0.9 | 3 | 0.84 | 1.00 |
| 0.9-1.0 | 4 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1031 [-0.1316, +0.0074]
- lineament_between_candidate_and_nearest_well: -0.0150 [-0.0556, +0.0182]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**gb35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0597 [+0.0034, +0.1005] *
- lineament_between_candidate_and_nearest_well: -0.0008 [-0.0277, +0.0305]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
