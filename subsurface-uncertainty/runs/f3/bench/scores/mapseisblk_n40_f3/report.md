# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.191 | 2.008 | 0.246 | 0.829 | 1.00 | 164/330 | 42.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapseisblk): Brier 0.0783, ECE 0.0774, reservoir fraction 0.101.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 131 | 0.00 | 0.11 |
| 0.1-0.2 | 2 | 0.12 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 32 | 0.38 | 0.06 |
| 0.4-0.5 | 33 | 0.44 | 0.00 |
| 0.5-0.6 | 7 | 0.56 | 0.00 |
| 0.6-0.7 | 12 | 0.62 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.9-1.0 | 111 | 1.00 | 0.73 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0335 [-0.0871, +0.0712]
- lineament_between_candidate_and_nearest_well: -0.0185 [-0.1045, +0.0375]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**ik_mapseisblk minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0138 [-0.2162, +0.2274]
- lineament_between_candidate_and_nearest_well: +0.0384 [-0.1069, +0.1825]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
