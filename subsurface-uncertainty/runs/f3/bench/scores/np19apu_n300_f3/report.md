# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.233 | 0.714 | 0.159 | 0.535 | 0.36 | 1/330 | 58.6 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19apu): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 112 | 0.07 | 0.26 |
| 0.1-0.2 | 166 | 0.14 | 0.28 |
| 0.2-0.3 | 39 | 0.23 | 0.41 |
| 0.3-0.4 | 12 | 0.35 | 0.50 |
| 0.4-0.5 | 1 | 0.41 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0506 [-0.1643, +0.1553]
- lineament_between_candidate_and_nearest_well: +0.0298 [-0.0255, +0.0878]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**np19apu minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0295 [-0.0743, +0.0388]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0057, +0.0399]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
