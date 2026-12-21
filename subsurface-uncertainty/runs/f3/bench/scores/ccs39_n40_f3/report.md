# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.155 | 0.569 | 0.177 | 0.901 | 0.97 | 154/330 | 34.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs39): Brier 0.0719, ECE 0.0602, reservoir fraction 0.101.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 77 | 0.03 | 0.03 |
| 0.1-0.2 | 36 | 0.15 | 0.14 |
| 0.2-0.3 | 24 | 0.25 | 0.12 |
| 0.3-0.4 | 39 | 0.34 | 0.05 |
| 0.4-0.5 | 7 | 0.44 | 0.00 |
| 0.5-0.6 | 23 | 0.53 | 0.09 |
| 0.6-0.7 | 11 | 0.66 | 0.18 |
| 0.7-0.8 | 5 | 0.75 | 0.00 |
| 0.8-0.9 | 28 | 0.85 | 0.50 |
| 0.9-1.0 | 80 | 0.98 | 0.84 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0006 [-0.0420, +0.0482]
- lineament_between_candidate_and_nearest_well: -0.0517 [-0.1417, +0.0123]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**ccs39 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0480 [-0.1687, +0.2039]
- lineament_between_candidate_and_nearest_well: +0.0052 [-0.1426, +0.1601]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
