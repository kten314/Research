# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.201 | 0.616 | 0.085 | 0.488 | 0.31 | 11/348 | 54.2 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (np19apu): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 52 | 0.07 | 0.33 |
| 0.1-0.2 | 165 | 0.15 | 0.22 |
| 0.2-0.3 | 96 | 0.24 | 0.23 |
| 0.3-0.4 | 24 | 0.33 | 0.38 |
| 0.4-0.5 | 10 | 0.42 | 0.30 |
| 0.5-0.6 | 1 | 0.54 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0239 [-0.0765, +0.0722]
- lineament_between_candidate_and_nearest_well: +0.0021 [-0.0720, +0.0580]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**np19apu minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0175 [-0.0413, +0.0013]
- lineament_between_candidate_and_nearest_well: +0.0022 [-0.0212, +0.0203]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
