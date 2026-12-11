# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.243 | 0.771 | 0.203 | 0.606 | 0.42 | 1/330 | 58.6 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19a): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 213 | 0.06 | 0.25 |
| 0.1-0.2 | 99 | 0.14 | 0.35 |
| 0.2-0.3 | 16 | 0.25 | 0.44 |
| 0.3-0.4 | 1 | 0.34 | 1.00 |
| 0.5-0.6 | 1 | 0.59 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0442 [-0.1828, +0.1783]
- lineament_between_candidate_and_nearest_well: +0.0205 [-0.0576, +0.0861]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**np19a minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.0879, +0.0634]
- lineament_between_candidate_and_nearest_well: +0.0059 [-0.0360, +0.0379]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
