# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.260 | 1.448 | 0.327 | 0.838 | 0.97 | 220/330 | 60.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs37): Brier 0.0857, ECE 0.0804, reservoir fraction 0.101.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 31 | 0.03 | 0.16 |
| 0.1-0.2 | 33 | 0.15 | 0.15 |
| 0.2-0.3 | 20 | 0.25 | 0.05 |
| 0.3-0.4 | 26 | 0.34 | 0.00 |
| 0.4-0.5 | 19 | 0.44 | 0.00 |
| 0.5-0.6 | 33 | 0.54 | 0.03 |
| 0.6-0.7 | 28 | 0.66 | 0.11 |
| 0.7-0.8 | 12 | 0.75 | 0.08 |
| 0.8-0.9 | 20 | 0.86 | 0.25 |
| 0.9-1.0 | 108 | 0.99 | 0.70 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0549 [-0.0569, +0.1172]
- lineament_between_candidate_and_nearest_well: -0.0481 [-0.1700, +0.0338]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**ccs37 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1023 [-0.1848, +0.2734]
- lineament_between_candidate_and_nearest_well: +0.0088 [-0.1694, +0.1816]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
