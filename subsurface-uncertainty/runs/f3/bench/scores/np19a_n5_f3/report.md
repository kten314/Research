# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.148 | 0.456 | 0.060 | 0.830 | 0.73 | 98/330 | 34.4 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19a): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 59 | 0.06 | 0.02 |
| 0.1-0.2 | 77 | 0.15 | 0.12 |
| 0.2-0.3 | 48 | 0.25 | 0.19 |
| 0.3-0.4 | 48 | 0.34 | 0.31 |
| 0.4-0.5 | 29 | 0.44 | 0.48 |
| 0.5-0.6 | 28 | 0.55 | 0.71 |
| 0.6-0.7 | 16 | 0.66 | 0.56 |
| 0.7-0.8 | 18 | 0.74 | 0.83 |
| 0.8-0.9 | 7 | 0.84 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0269 [-0.0770, +0.0438]
- lineament_between_candidate_and_nearest_well: -0.0255 [-0.0721, +0.0331]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**np19a minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1360 [+0.0163, +0.1774] *
- lineament_between_candidate_and_nearest_well: -0.0113 [-0.0324, +0.0141]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
