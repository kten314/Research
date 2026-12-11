# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.223 | 0.704 | 0.155 | 0.580 | 0.52 | 3/330 | 56.4 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19ap): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 148 | 0.06 | 0.27 |
| 0.1-0.2 | 99 | 0.14 | 0.18 |
| 0.2-0.3 | 56 | 0.24 | 0.39 |
| 0.3-0.4 | 24 | 0.35 | 0.58 |
| 0.4-0.5 | 3 | 0.43 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0217 [-0.1599, +0.2215]
- lineament_between_candidate_and_nearest_well: -0.0839 [-0.1859, +0.0256]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**np19ap minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0257 [-0.0037, +0.0694]
- lineament_between_candidate_and_nearest_well: -0.0270 [-0.0391, -0.0005] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
