# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.223 | 0.673 | 0.145 | 0.600 | 0.39 | 4/330 | 58.8 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19apu): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 106 | 0.07 | 0.20 |
| 0.1-0.2 | 142 | 0.14 | 0.31 |
| 0.2-0.3 | 57 | 0.24 | 0.35 |
| 0.3-0.4 | 21 | 0.33 | 0.52 |
| 0.4-0.5 | 4 | 0.43 | 0.25 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0542 [-0.1491, +0.1902]
- lineament_between_candidate_and_nearest_well: -0.0547 [-0.1474, +0.0518]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**np19apu minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0068 [-0.0244, +0.0302]
- lineament_between_candidate_and_nearest_well: +0.0023 [-0.0043, +0.0073]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
