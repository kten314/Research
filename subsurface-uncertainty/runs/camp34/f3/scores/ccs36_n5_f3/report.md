# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.201 | 0.560 | 0.224 | 0.773 | 0.70 | 239/330 | 59.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.627 | 0.221 | 1.000 | 1.00 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs36): Brier 0.0846, ECE 0.0738, reservoir fraction 0.101.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 45 | 0.03 | 0.00 |
| 0.1-0.2 | 35 | 0.14 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.36 | 0.75 |
| 0.4-0.5 | 12 | 0.44 | 0.42 |
| 0.5-0.6 | 88 | 0.54 | 0.30 |
| 0.6-0.7 | 106 | 0.65 | 0.29 |
| 0.7-0.8 | 9 | 0.75 | 0.89 |
| 0.8-0.9 | 19 | 0.83 | 1.00 |
| 0.9-1.0 | 5 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1429 [+0.0862, +0.1900] *
- lineament_between_candidate_and_nearest_well: -0.0114 [-0.0141, +0.0356]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0475 [-0.5456, +0.2945]
- lineament_between_candidate_and_nearest_well: +0.0424 [-0.0061, +0.0879]

**ccs36 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1904 [-0.1995, +0.7137]
- lineament_between_candidate_and_nearest_well: -0.0538 [-0.0698, +0.0009]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
