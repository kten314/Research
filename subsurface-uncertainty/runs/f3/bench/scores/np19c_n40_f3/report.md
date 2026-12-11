# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.292 | 0.982 | 0.256 | 0.536 | 0.21 | 58/330 | 68.4 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19c): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 179 | 0.03 | 0.31 |
| 0.1-0.2 | 49 | 0.14 | 0.35 |
| 0.2-0.3 | 28 | 0.24 | 0.25 |
| 0.3-0.4 | 16 | 0.34 | 0.31 |
| 0.4-0.5 | 17 | 0.44 | 0.29 |
| 0.5-0.6 | 9 | 0.54 | 0.44 |
| 0.6-0.7 | 9 | 0.63 | 0.11 |
| 0.7-0.8 | 8 | 0.76 | 0.25 |
| 0.8-0.9 | 10 | 0.84 | 0.10 |
| 0.9-1.0 | 5 | 0.96 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0178 [-0.1455, +0.1367]
- lineament_between_candidate_and_nearest_well: -0.0772 [-0.1843, +0.0390]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**np19c minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0296 [-0.0190, +0.0469]
- lineament_between_candidate_and_nearest_well: -0.0203 [-0.0651, -0.0013] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
