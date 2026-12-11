# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.192 | 0.576 | 0.134 | 0.754 | 0.65 | 14/330 | 51.8 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19a): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 113 | 0.07 | 0.12 |
| 0.1-0.2 | 130 | 0.15 | 0.24 |
| 0.2-0.3 | 46 | 0.25 | 0.46 |
| 0.3-0.4 | 27 | 0.35 | 0.70 |
| 0.4-0.5 | 8 | 0.45 | 0.88 |
| 0.5-0.6 | 5 | 0.54 | 1.00 |
| 0.6-0.7 | 1 | 0.62 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0131 [-0.1052, +0.2023]
- lineament_between_candidate_and_nearest_well: -0.0784 [-0.1675, +0.0233]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**np19a minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0343 [+0.0033, +0.0772] *
- lineament_between_candidate_and_nearest_well: -0.0215 [-0.0394, -0.0013] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
