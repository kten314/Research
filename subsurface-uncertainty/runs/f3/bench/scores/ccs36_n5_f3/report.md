# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.222 | 0.646 | 0.301 | 0.908 | 0.82 | 227/330 | 52.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs36): Brier 0.0790, ECE 0.0656, reservoir fraction 0.101.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 11 | 0.06 | 0.00 |
| 0.1-0.2 | 55 | 0.16 | 0.00 |
| 0.2-0.3 | 18 | 0.25 | 0.00 |
| 0.3-0.4 | 19 | 0.35 | 0.00 |
| 0.4-0.5 | 8 | 0.44 | 0.12 |
| 0.5-0.6 | 44 | 0.53 | 0.14 |
| 0.6-0.7 | 34 | 0.66 | 0.18 |
| 0.7-0.8 | 14 | 0.75 | 0.14 |
| 0.8-0.9 | 59 | 0.85 | 0.47 |
| 0.9-1.0 | 68 | 0.96 | 0.79 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0958 [-0.1028, +0.1658]
- lineament_between_candidate_and_nearest_well: -0.0592 [-0.1571, +0.0067]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**ccs36 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2586 [+0.0017, +0.3302] *
- lineament_between_candidate_and_nearest_well: -0.0450 [-0.1396, +0.0594]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
