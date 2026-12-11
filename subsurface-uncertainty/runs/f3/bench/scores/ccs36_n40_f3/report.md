# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.279 | 2.329 | 0.339 | 0.810 | 1.00 | 209/330 | 56.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs36): Brier 0.0909, ECE 0.0880, reservoir fraction 0.101.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 67 | 0.02 | 0.15 |
| 0.1-0.2 | 26 | 0.15 | 0.04 |
| 0.2-0.3 | 11 | 0.25 | 0.00 |
| 0.3-0.4 | 17 | 0.33 | 0.06 |
| 0.4-0.5 | 13 | 0.44 | 0.08 |
| 0.5-0.6 | 23 | 0.52 | 0.00 |
| 0.6-0.7 | 23 | 0.66 | 0.04 |
| 0.7-0.8 | 9 | 0.75 | 0.22 |
| 0.8-0.9 | 13 | 0.85 | 0.00 |
| 0.9-1.0 | 128 | 0.99 | 0.63 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0746 [-0.0593, +0.1572]
- lineament_between_candidate_and_nearest_well: -0.0513 [-0.1833, +0.0298]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**ccs36 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1220 [-0.1891, +0.3134]
- lineament_between_candidate_and_nearest_well: +0.0056 [-0.1857, +0.1773]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
