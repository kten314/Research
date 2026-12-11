# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.092 | 0.331 | 0.182 | 0.978 | 0.92 | 130/330 | 14.2 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (tta27r): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 49 | 0.06 | 0.00 |
| 0.1-0.2 | 57 | 0.16 | 0.00 |
| 0.2-0.3 | 62 | 0.24 | 0.02 |
| 0.3-0.4 | 32 | 0.35 | 0.00 |
| 0.4-0.5 | 25 | 0.44 | 0.28 |
| 0.5-0.6 | 35 | 0.54 | 0.71 |
| 0.6-0.7 | 24 | 0.66 | 0.75 |
| 0.7-0.8 | 30 | 0.74 | 1.00 |
| 0.8-0.9 | 16 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0260, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0187 [-0.0430, +0.0053]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**tta27r minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0481 [-0.0948, +0.1645]
- lineament_between_candidate_and_nearest_well: +0.0382 [-0.0645, +0.1401]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
