# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.288 | 0.893 | 0.258 | 0.580 | 0.27 | 71/330 | 67.6 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19c): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 149 | 0.03 | 0.21 |
| 0.1-0.2 | 57 | 0.14 | 0.53 |
| 0.2-0.3 | 26 | 0.25 | 0.31 |
| 0.3-0.4 | 27 | 0.35 | 0.30 |
| 0.4-0.5 | 10 | 0.45 | 0.30 |
| 0.5-0.6 | 6 | 0.57 | 0.33 |
| 0.6-0.7 | 14 | 0.65 | 0.21 |
| 0.7-0.8 | 15 | 0.76 | 0.27 |
| 0.8-0.9 | 12 | 0.85 | 0.42 |
| 0.9-1.0 | 14 | 0.94 | 0.14 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0788 [-0.1804, +0.1627]
- lineament_between_candidate_and_nearest_well: -0.0390 [-0.1487, +0.0441]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**np19c minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0840 [-0.0063, +0.1626]
- lineament_between_candidate_and_nearest_well: -0.0248 [-0.0625, +0.0156]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
