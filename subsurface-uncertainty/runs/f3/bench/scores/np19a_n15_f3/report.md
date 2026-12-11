# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.174 | 0.525 | 0.068 | 0.763 | 0.64 | 58/330 | 46.4 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19a): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 78 | 0.06 | 0.09 |
| 0.1-0.2 | 98 | 0.14 | 0.18 |
| 0.2-0.3 | 66 | 0.25 | 0.27 |
| 0.3-0.4 | 30 | 0.34 | 0.63 |
| 0.4-0.5 | 22 | 0.45 | 0.55 |
| 0.5-0.6 | 19 | 0.55 | 0.63 |
| 0.6-0.7 | 9 | 0.63 | 0.56 |
| 0.7-0.8 | 7 | 0.72 | 0.86 |
| 0.8-0.9 | 1 | 0.81 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0020 [-0.0929, +0.0689]
- lineament_between_candidate_and_nearest_well: -0.0058 [-0.0567, +0.0303]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**np19a minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0435 [+0.0059, +0.0984] *
- lineament_between_candidate_and_nearest_well: -0.0138 [-0.0470, +0.0061]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
