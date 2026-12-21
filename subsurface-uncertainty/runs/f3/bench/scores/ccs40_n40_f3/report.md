# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.122 | 0.409 | 0.130 | 0.915 | 0.92 | 146/330 | 32.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs40): Brier 0.0625, ECE 0.0470, reservoir fraction 0.101.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 79 | 0.02 | 0.01 |
| 0.1-0.2 | 45 | 0.15 | 0.09 |
| 0.2-0.3 | 18 | 0.25 | 0.11 |
| 0.3-0.4 | 42 | 0.34 | 0.14 |
| 0.4-0.5 | 14 | 0.44 | 0.14 |
| 0.5-0.6 | 20 | 0.53 | 0.05 |
| 0.6-0.7 | 22 | 0.65 | 0.05 |
| 0.7-0.8 | 4 | 0.75 | 0.75 |
| 0.8-0.9 | 41 | 0.84 | 0.85 |
| 0.9-1.0 | 45 | 0.95 | 0.93 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0317 [-0.0762, +0.0360]
- lineament_between_candidate_and_nearest_well: -0.0265 [-0.0903, +0.0185]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**ccs40 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0156 [-0.1948, +0.1922]
- lineament_between_candidate_and_nearest_well: +0.0304 [-0.0959, +0.1662]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
