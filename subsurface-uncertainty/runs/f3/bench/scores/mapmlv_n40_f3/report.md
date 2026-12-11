# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.090 | 0.321 | 0.060 | 0.931 | 0.92 | 97/330 | 22.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapmlv): Brier 0.0613, ECE 0.0508, reservoir fraction 0.101.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 131 | 0.05 | 0.01 |
| 0.1-0.2 | 80 | 0.14 | 0.17 |
| 0.2-0.3 | 9 | 0.25 | 0.33 |
| 0.3-0.4 | 13 | 0.34 | 0.31 |
| 0.4-0.5 | 9 | 0.44 | 0.44 |
| 0.5-0.6 | 16 | 0.54 | 0.25 |
| 0.6-0.7 | 15 | 0.65 | 0.87 |
| 0.7-0.8 | 7 | 0.75 | 1.00 |
| 0.8-0.9 | 11 | 0.84 | 0.73 |
| 0.9-1.0 | 39 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0405, +0.0899]
- lineament_between_candidate_and_nearest_well: +0.0133 [+0.0036, +0.0482] *

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**ik_mapmlv minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0330 [-0.0581, +0.1325]
- lineament_between_candidate_and_nearest_well: +0.0702 [-0.0281, +0.1584]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
