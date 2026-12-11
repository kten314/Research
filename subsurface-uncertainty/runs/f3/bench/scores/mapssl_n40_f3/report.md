# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.083 | 0.845 | 0.118 | 0.880 | 1.00 | 82/330 | 14.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapssl): Brier 0.0625, ECE 0.0615, reservoir fraction 0.101.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 190 | 0.00 | 0.09 |
| 0.1-0.2 | 6 | 0.12 | 0.00 |
| 0.3-0.4 | 52 | 0.37 | 0.04 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.6-0.7 | 3 | 0.62 | 0.00 |
| 0.9-1.0 | 77 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0520 [-0.1814, +0.0429]
- lineament_between_candidate_and_nearest_well: +0.0143 [-0.0089, +0.0618]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**ik_mapssl minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.1568, +0.1991]
- lineament_between_candidate_and_nearest_well: +0.0713 [-0.0089, +0.1491]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
