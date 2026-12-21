# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.156 | 0.605 | 0.178 | 0.896 | 0.97 | 153/330 | 34.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs38): Brier 0.0687, ECE 0.0565, reservoir fraction 0.101.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 78 | 0.03 | 0.04 |
| 0.1-0.2 | 36 | 0.15 | 0.14 |
| 0.2-0.3 | 26 | 0.25 | 0.08 |
| 0.3-0.4 | 37 | 0.34 | 0.05 |
| 0.4-0.5 | 9 | 0.44 | 0.11 |
| 0.5-0.6 | 21 | 0.53 | 0.10 |
| 0.6-0.7 | 10 | 0.67 | 0.10 |
| 0.7-0.8 | 5 | 0.75 | 0.00 |
| 0.8-0.9 | 28 | 0.85 | 0.50 |
| 0.9-1.0 | 80 | 0.98 | 0.84 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0025 [-0.0480, +0.0473]
- lineament_between_candidate_and_nearest_well: -0.0506 [-0.1412, +0.0127]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**ccs38 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0449 [-0.1684, +0.2032]
- lineament_between_candidate_and_nearest_well: +0.0064 [-0.1416, +0.1605]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
