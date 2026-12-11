# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.073 | 0.282 | 0.151 | 0.981 | 0.94 | 114/330 | 9.8 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (tta27s): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 46 | 0.06 | 0.00 |
| 0.1-0.2 | 102 | 0.15 | 0.01 |
| 0.2-0.3 | 52 | 0.24 | 0.02 |
| 0.3-0.4 | 16 | 0.36 | 0.06 |
| 0.4-0.5 | 14 | 0.45 | 0.43 |
| 0.5-0.6 | 18 | 0.56 | 0.67 |
| 0.6-0.7 | 28 | 0.65 | 0.79 |
| 0.7-0.8 | 21 | 0.75 | 1.00 |
| 0.8-0.9 | 31 | 0.85 | 1.00 |
| 0.9-1.0 | 2 | 0.91 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0140 [-0.0431, +0.0276]
- lineament_between_candidate_and_nearest_well: -0.0131 [-0.0368, +0.0074]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**tta27s minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0334 [-0.1061, +0.1614]
- lineament_between_candidate_and_nearest_well: +0.0439 [-0.0581, +0.1445]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
