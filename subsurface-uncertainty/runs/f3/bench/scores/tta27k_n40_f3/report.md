# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.116 | 0.362 | 0.191 | 0.980 | 0.92 | 164/330 | 26.8 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (tta27k): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 70 | 0.02 | 0.00 |
| 0.1-0.2 | 12 | 0.16 | 0.00 |
| 0.2-0.3 | 66 | 0.25 | 0.00 |
| 0.3-0.4 | 18 | 0.34 | 0.00 |
| 0.4-0.5 | 9 | 0.45 | 0.00 |
| 0.5-0.6 | 13 | 0.56 | 0.08 |
| 0.6-0.7 | 29 | 0.66 | 0.10 |
| 0.7-0.8 | 32 | 0.76 | 0.66 |
| 0.8-0.9 | 32 | 0.85 | 0.72 |
| 0.9-1.0 | 49 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0185 [-0.0273, +0.0910]
- lineament_between_candidate_and_nearest_well: -0.0419 [-0.1023, +0.0099]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**tta27k minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0659 [-0.1582, +0.1911]
- lineament_between_candidate_and_nearest_well: +0.0150 [-0.1245, +0.1569]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
